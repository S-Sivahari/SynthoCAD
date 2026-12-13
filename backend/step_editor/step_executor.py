import math
import os
import re
import sys
import json
import logging
import subprocess
import tempfile
import uuid
from pathlib import Path
from typing import Dict, Any, List, Set

import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing
from OCP.TopTools import TopTools_ListOfShape
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.GeomAbs import GeomAbs_Cylinder
from OCP.gp import gp_Vec
from OCP.TopAbs import TopAbs_REVERSED

from step_editor import edit_rules, step_analyzer
from core import config
from core.geometry_check import GeometryError, check_step
from utils.logger import setup_logger

logger = setup_logger('synthocad.step_editor', 'step_editor.log')

# ---------------------------------------------------------------------------
# Isolated boolean helper
# ---------------------------------------------------------------------------
_CYLINDER_WORKER = """
import sys, json, cadquery as cq
p = json.loads(sys.argv[1])
model  = cq.importers.importStep(p['step_in'])
base   = cq.Vector(*p['base'])
moved  = base + cq.Vector(*p['delta'])
axis   = cq.Vector(*p['axis'])
old_r, new_r, height, tol = p['old_radius'], p['new_radius'], p['height'], p['tol']
is_hole = p['is_hole']

def ring(origin, outer, inner=0.0):
    wp = cq.Workplane(cq.Plane(origin=origin, normal=axis)).circle(outer)
    if inner > tol:
        wp = wp.circle(inner)
    return wp.extrude(height)

def volume(wp):
    return sum(s.Volume() for s in wp.solids().vals())

def cut_checked(target, tool):
    result = target.cut(tool)
    if volume(target) - volume(result) <= 1e-6:
        raise ValueError('There is no material to cut at the requested position.')
    return result

# Tools span exactly the length of the existing cylinder, so nothing can
# protrude beyond the part.
if p.get('fill'):
    result = model.union(ring(base, old_r + tol))
elif cq.Vector(*p['delta']).Length < 1e-9:
    grow = new_r > old_r
    outer, inner = (new_r, old_r - tol) if grow else (old_r + tol, new_r)
    if is_hole != grow:
        result = model.union(ring(base, outer, inner))
    else:
        result = cut_checked(model, ring(base, outer, inner))
elif is_hole:
    result = cut_checked(model.union(ring(base, old_r + tol)), ring(moved, new_r))
else:
    result = model.cut(ring(base, old_r + tol)).union(ring(moved, new_r))
cq.exporters.export(result, p['step_out'])
"""

_CREATE_WORKER = """
import sys, json, cadquery as cq
p = json.loads(sys.argv[1])
model   = cq.importers.importStep(p['step_in'])
loc     = p['loc']
axis    = p['axis']
radius  = p['radius']
height  = p['height']
is_hole = p['is_hole']
ftype   = p.get('feat_type', 'cylinder')
top_r   = p.get('top_radius', 0.0)
plane   = cq.Plane(origin=cq.Vector(*loc), normal=cq.Vector(*axis))
if ftype == 'cone':
    tip = max(top_r, 0.001)
    tool = cq.Workplane(plane).circle(radius).workplane(offset=height).circle(tip).loft()
else:
    tool = cq.Workplane(plane).circle(radius).extrude(height)
if is_hole:
    result = model.cut(tool)
    before = sum(s.Volume() for s in model.solids().vals())
    if before - sum(s.Volume() for s in result.solids().vals()) <= 1e-6:
        raise ValueError('There is no material to cut at the requested position.')
else:
    result = model.union(tool)
cq.exporters.export(result, p['step_out'])
"""


_EDGE_WORKER = """
import sys, json, cadquery as cq
from OCP.TopAbs import TopAbs_EDGE, TopAbs_FACE
from OCP.TopExp import TopExp
from OCP.TopTools import TopTools_IndexedDataMapOfShapeListOfShape
p = json.loads(sys.argv[1])
model = cq.importers.importStep(p['step_in'])
scope, size = p['scope'], p['size']
if scope == 'face':
    target = cq.Vector(*p['face_center'])
    face = min(model.faces().vals(), key=lambda f: (f.Center() - target).Length)
    picked = cq.Workplane(obj=face).edges()
elif scope in ('top', 'bottom'):
    picked = model.faces('>Z' if scope == 'top' else '<Z').edges()
elif scope == 'vertical':
    picked = model.edges('|Z')
else:
    picked = model.edges()

# The seam of a hole or cylinder borders a single face; it is not a real corner.
owners = TopTools_IndexedDataMapOfShapeListOfShape()
TopExp.MapShapesAndAncestors_s(model.val().wrapped, TopAbs_EDGE, TopAbs_FACE, owners)
def is_corner(edge):
    if not owners.Contains(edge.wrapped):
        return False
    faces = list(owners.FindFromKey(edge.wrapped))
    return len(faces) == 2 and not faces[0].IsSame(faces[1])
edges = [e for e in picked.vals() if is_corner(e)]
if not edges:
    raise ValueError('There are no matching edges.')
solid = model.solids().vals()
if len(solid) != 1:
    raise ValueError('Edges can only be rounded or bevelled on a single solid.')
result = solid[0].fillet(size, edges) if p['kind'] == 'fillet' else solid[0].chamfer(size, None, edges)
if not result.isValid():
    raise ValueError('The size is too large for the selected edges.')
cq.exporters.export(cq.Workplane(obj=result), p['step_out'])
print(len(edges))
"""


def _run_isolated_worker(worker_script: str, params: dict, label: str, timeout: int = 120) -> "cq.Workplane":
    """
    Generic helper: exports current_model (keyed as 'step_in') to a temp file,
    runs worker_script in a child process, reads back 'step_out'.
    params must already include 'step_in' and 'step_out' keys pointing to
    the temp files (created by the caller).
    """
    params_json = json.dumps(params)
    logger.info(f"[Execute] Spawning isolated subprocess: {label} (timeout={timeout}s)")
    try:
        proc = subprocess.run(
            [sys.executable, '-c', worker_script, params_json],
            timeout=timeout,
            capture_output=True,
            text=True,
        )
    except subprocess.TimeoutExpired:
        raise ValueError(f"{label} timed out after {timeout}s. Model may be too complex.")

    if proc.returncode != 0:
        stderr = proc.stderr.strip() or "(no stderr)"
        logger.error(f"[Execute] {label} subprocess failed (exit {proc.returncode}): {stderr}")
        raise ValueError(f"{label} crashed (exit {proc.returncode}). Details: {stderr}")

    if not os.path.exists(params['step_out']) or os.path.getsize(params['step_out']) == 0:
        raise ValueError(f"{label} subprocess succeeded but output STEP is missing/empty.")

    logger.info(f"[Execute] {label} succeeded. Loading result...")
    return cq.importers.importStep(params['step_out'])


def _cylinder_span(faces: list, index: int) -> Dict[str, Any]:
    """Find the full axial extent of the cylinder that face *index* belongs to.

    A single hole or boss is often split into several faces, so coaxial faces of
    equal radius that touch each other are treated as one cylinder.
    """
    def describe(face):
        surface = BRepAdaptor_Surface(face.wrapped)
        if surface.GetType() != GeomAbs_Cylinder:
            return None
        cylinder = surface.Cylinder()
        origin, direction = cylinder.Axis().Location(), cylinder.Axis().Direction()
        return {
            "radius": cylinder.Radius(),
            "origin": cq.Vector(origin.X(), origin.Y(), origin.Z()),
            "axis": cq.Vector(direction.X(), direction.Y(), direction.Z()),
            "u": abs(surface.LastUParameter() - surface.FirstUParameter()),
            "v": (surface.FirstVParameter(), surface.LastVParameter()),
            "is_hole": face.wrapped.Orientation() == TopAbs_REVERSED,
        }

    target = describe(faces[index])
    if target is None:
        raise ValueError(f"Face f{index} is not cylindrical.")
    origin, axis = target["origin"], target["axis"]

    coaxial = []
    for face_index, face in enumerate(faces):
        other = describe(face)
        if other is None:
            continue
        offset = other["origin"] - origin
        if (abs(abs(other["axis"].dot(axis)) - 1) > 1e-6
                or (offset - axis * offset.dot(axis)).Length > 1e-3):
            continue
        sign = 1 if other["axis"].dot(axis) > 0 else -1
        ends = sorted(offset.dot(axis) + sign * v for v in other["v"])
        coaxial.append({**other, "start": ends[0], "end": ends[1], "index": face_index})

    same = [c for c in coaxial
            if c["is_hole"] == target["is_hole"] and abs(c["radius"] - target["radius"]) < 1e-3]
    start, end = sorted(target["v"])
    group = []
    grew = True
    while grew:
        grew = False
        for c in list(same):
            if c["start"] <= end + 1e-3 and c["end"] >= start - 1e-3:
                start, end = min(start, c["start"]), max(end, c["end"])
                group.append(c)
                same.remove(c)
                grew = True

    coverage = sum(c["u"] * (c["end"] - c["start"]) for c in group) / (2 * math.pi * (end - start))
    if coverage < 0.75:
        raise ValueError(
            f"Face f{index} is only part of a cylinder (such as a fillet or rounded "
            "edge), so it cannot be resized or moved this way."
        )

    hollow = any(
        c["is_hole"] and c["radius"] < target["radius"] - 1e-3
        and c["start"] < end - 1e-3 and c["end"] > start + 1e-3
        for c in coaxial
    )
    return {
        "base": origin + axis * start,
        "axis": axis,
        "height": end - start,
        "radius": target["radius"],
        "origin": origin,
        "is_hole": target["is_hole"],
        "hollow_boss": hollow and not target["is_hole"],
        "indices": sorted(c["index"] for c in group),
    }


def _isolated_modify_cylinder(
    current_model: "cq.Workplane",
    span: Dict[str, Any],
    new_radius: float,
    delta: "cq.Vector",
    timeout: int = 120,
    fill: bool = False,
) -> "cq.Workplane":
    """Resize and/or move a hole or boss in an isolated subprocess, so that a
    C-level OCC abort() cannot kill the Flask process."""
    tmp_in  = tempfile.NamedTemporaryFile(suffix='.step', delete=False)
    tmp_out = tempfile.NamedTemporaryFile(suffix='.step', delete=False)
    tmp_in.close(); tmp_out.close()
    try:
        cq.exporters.export(current_model, tmp_in.name)
        params = {
            'step_in': tmp_in.name, 'step_out': tmp_out.name,
            'base': span['base'].toTuple(), 'axis': span['axis'].toTuple(),
            'height': span['height'], 'old_radius': span['radius'],
            'new_radius': new_radius, 'delta': delta.toTuple(),
            'is_hole': span['is_hole'], 'tol': 0.01, 'fill': fill,
        }
        return _run_isolated_worker(_CYLINDER_WORKER, params, 'Cylinder edit', timeout)
    finally:
        for p in (tmp_in.name, tmp_out.name):
            try: os.unlink(p)
            except OSError: pass


def _isolated_create(
    current_model: "cq.Workplane",
    loc: list, axis: list,
    radius: float, height: float,
    is_hole: bool,
    feat_type: str = 'cylinder',
    top_radius: float = 0.0,
    timeout: int = 120,
) -> "cq.Workplane":
    """Create a new cylinder or cone feature (hole or boss) in an isolated subprocess."""
    tmp_in  = tempfile.NamedTemporaryFile(suffix='.step', delete=False)
    tmp_out = tempfile.NamedTemporaryFile(suffix='.step', delete=False)
    tmp_in.close(); tmp_out.close()
    try:
        cq.exporters.export(current_model, tmp_in.name)
        params = {
            'step_in': tmp_in.name, 'step_out': tmp_out.name,
            'loc': loc, 'axis': axis, 'radius': radius, 'height': height,
            'is_hole': is_hole, 'feat_type': feat_type, 'top_radius': top_radius,
        }
        return _run_isolated_worker(_CREATE_WORKER, params, f'Create {feat_type}', timeout)
    finally:
        for p in (tmp_in.name, tmp_out.name):
            try: os.unlink(p)
            except OSError: pass


def _isolated_edge_treatment(current_model: "cq.Workplane", kind: str, size: float, scope: str,
                             face_center: tuple = None, timeout: int = 120) -> "cq.Workplane":
    """Fillet or chamfer edges in an isolated subprocess."""
    with tempfile.TemporaryDirectory() as folder:
        params = {
            'step_in': os.path.join(folder, 'in.step'), 'step_out': os.path.join(folder, 'out.step'),
            'kind': kind, 'size': size, 'scope': scope, 'face_center': face_center,
        }
        cq.exporters.export(current_model, params['step_in'])
        try:
            return _run_isolated_worker(_EDGE_WORKER, params, kind.capitalize(), timeout)
        except ValueError as e:
            logger.warning(f"[Execute] {kind} failed: {e}")
            raise ValueError(
                f"A {_fmt(size)} mm {kind} does not fit on those edges. Try a smaller size, "
                "or fewer edges (for example only the top edges)."
            ) from None


def _find_current_face(current_model: "cq.Workplane", original: "cq.Face") -> "cq.Face":
    """The face of the edited model that corresponds to *original*.

    Earlier actions in the same request may have reshaped a face: filling a hole
    completes the surface around it, and thickening a part makes its sides and
    holes longer. Using the old outline would leave plugs and steps behind.
    """
    kind = original.geomType()
    if kind not in ("PLANE", "CYLINDER"):
        return original

    def same_surface(face):
        if face.geomType() != kind:
            return False
        if kind == "PLANE":
            normal = original.normalAt()
            return (face.normalAt().dot(normal) > 1 - 1e-6
                    and abs((face.Center() - original.Center()).dot(normal)) < 1e-3)
        a, b = BRepAdaptor_Surface(face.wrapped).Cylinder(), BRepAdaptor_Surface(original.wrapped).Cylinder()
        return abs(a.Radius() - b.Radius()) < 1e-3 and any(
            b.Axis().IsCoaxial(axis, 1e-6, 1e-3) for axis in (a.Axis(), a.Axis().Reversed()))

    matches = [f for f in current_model.faces().vals() if same_surface(f) and f.distance(original) < 1e-3]
    if not matches:
        return original
    return min(matches, key=lambda f: ((f.Center() - original.Center()).Length, -f.Area()))


def _get_action_from_llm(prompt: str, features: dict, provider: str = 'gemini') -> list:
    sys.path.append(str(Path(__file__).parent.parent))

    if provider == 'ollama':
        from services.ollama_service import call_ollama as _call_llm
        _kwargs = {'model': 'qwen2.5:7b', 'temperature': 0.0}
        _provider_label = 'Qwen (Ollama)'
    else:
        from services.gemini_service import call_gemini as _call_llm
        _kwargs = {'temperature': 0.0, 'json_mode': True}
        _provider_label = 'Gemini'

    context_str = json.dumps(features, indent=2)
    context_bytes = len(context_str.encode())
    logger.info(f"[LLM] Sending context: {context_bytes} bytes, "
                f"{len(features.get('cylinders', []))} cyls, "
                f"{len(features.get('planes', []))} planes")

    system_prompt = f"""You must output ONLY the raw JSON array. No explanation, no markdown, no prose.
You are an expert CAD geometric editing compiler. Your job is to translate the user's edit prompt into exact, deterministic geometric operations on the model features.

CRITICAL DIMENSIONAL RULES:
1. RADIUS vs DIAMETER:
   - When the user specifies "diameter", "dia", or "bore" (e.g. "diameter 10mm" or "10mm hole"), you MUST compute new_radius = diameter / 2.0 (e.g. 5.0).
   - NEVER set new_radius equal to the diameter value. new_radius is always half of the diameter.
2. RELATIVE vs ABSOLUTE CHANGES:
   - If the user says "increase/decrease by X" or "make it X larger/smaller":
     Look up the current radius/height of the target face in the features dictionary.
     Compute: new_radius = current_radius +/- (X / 2 if diameter, else X).
   - If the user says "set/change to X" or "make it X mm":
     Set the absolute value directly (remembering radius = diameter / 2).
3. FACE TARGETING:
   - If the prompt names a specific face (e.g. 'f0', 'f3'), your action MUST use that exact "face_id".
   - If the prompt does NOT name a face, examine the provided features (e.g. looking for is_hole: true, radius, coordinates) to select the closest matching face_id.
4. PLANAR EXTRUSIONS:
   - "extrude_face" takes "distance" in mm and moves the face along its outward "normal".
   - Positive distance pushes outward (adds material / makes block longer/taller).
   - Negative distance pushes inward (cuts material / makes block shorter/thinner).
   - Flat faces on the outside of the part carry a "side" label: top (+Z), bottom (-Z),
     right (+X), left (-X), back (+Y), front (-Y). "Thicker"/"taller" usually means the top face.
   - For an absolute size ("make it 15 mm thick"), distance = target size - current size.
5. HOLES AND BOSSES:
   - "holes_and_bosses" lists each complete hole or boss once. Use its "face_id".
   - "axis_point" is the centre of the hole on its axis. "reposition" moves that axis point to
     "new_location"; movement along the hole's own axis is ignored.
   - Coordinates are in mm in the model's frame; use bounding_box min/max/center for
     "centre", "corner", "edge" and similar positions.
   - New through-holes: start the tool just outside the part and make it long enough to pass
     through (e.g. location z = bounding_box max z + 1, axis [0, 0, -1], height = part height + 2).
6. If the request cannot be done with the supported actions, output [] (an empty array).

Existing features in the model:
{context_str}

User's edit prompt:
"{prompt}"

Supported actions:
1. Resize a Hole or Shaft / Cylinder:
   {{"action": "resize_hole", "face_id": "f5", "new_radius": 3.0}}
2. Defeature (Delete a hole, boss, or feature entirely):
   {{"action": "defeature", "face_id": "f12"}}
3. Extrude / Move a Planar Face (to change block length, height, or wall thickness):
   {{"action": "extrude_face", "face_id": "f4", "distance": 5.0}}
4. Reposition a Hole or Cylinder to a new XYZ location (keeps all other geometry):
   {{"action": "reposition", "face_id": "f5", "new_location": [x, y, z]}}
5. Create a brand-new Cylinder or cylindrical Hole:
   {{"action": "create_cylinder", "location": [x, y, z], "axis": [0, 0, 1], "radius": 5.0, "height": 20.0, "is_hole": false}}
6. Create a brand-new Cone:
   {{"action": "create_cone", "location": [x, y, z], "axis": [0, 0, 1], "base_radius": 10.0, "top_radius": 0.0, "height": 15.0, "is_hole": false}}
7. Round (fillet) or bevel (chamfer) edges. "edges" is "all", "top", "bottom", "vertical", or "face" together with a "face_id":
   {{"action": "fillet_edges", "edges": "top", "size": 2.0}}
   {{"action": "chamfer_edges", "edges": "face", "face_id": "f5", "size": 1.0}}

Output ONLY the raw JSON array.
"""
    
    try:
        logger.info(f"[LLM] Calling {_provider_label}...")
        response_text = _call_llm(system_prompt, **_kwargs)
        logger.info(f"[LLM] Raw response ({len(response_text)} chars): {response_text!r}")
        
        json_str = response_text
        if "```json" in json_str:
            json_str = json_str.split("```json")[1].split("```")[0]
            logger.debug("[LLM] Stripped ```json fences")
        elif "```" in json_str:
            json_str = json_str.split("```")[1].split("```")[0]
            logger.debug("[LLM] Stripped ``` fences")
            
        json_str = json_str.strip()
        logger.debug(f"[LLM] JSON string to parse: {json_str!r}")
        
        try:
            parsed = json.loads(json_str)
            result = parsed if isinstance(parsed, list) else [parsed]
            logger.info(f"[LLM] Parsed actions: {result}")
            return result
        except json.JSONDecodeError as je:
            logger.warning(f"[LLM] Direct JSON parse failed ({je}), trying fallback search")
            # Fallback search for list or dict
            start = response_text.find('[')
            end = response_text.rfind(']')
            if start != -1 and end != -1:
                extracted = response_text[start:end+1]
                logger.info(f"[LLM] Fallback array extract: {extracted!r}")
                result = json.loads(extracted)
                logger.info(f"[LLM] Fallback parsed actions: {result}")
                return result
            start = response_text.find('{')
            end = response_text.rfind('}')
            if start != -1 and end != -1:
                extracted = response_text[start:end+1]
                logger.info(f"[LLM] Fallback object extract: {extracted!r}")
                result = [json.loads(extracted)]
                logger.info(f"[LLM] Fallback parsed actions: {result}")
                return result
            raise ValueError("No JSON array/object found in LLM response.")
            
    except Exception as e:
        logger.error(f"[LLM] Failed to get action from LLM: {e}", exc_info=True)
        raise ValueError(f"Failed to interpret edit prompt using LLM: {e}")


# Fallback limits when no explicit face IDs are found in the prompt.
_MAX_LLM_CYLINDERS = 80
_MAX_LLM_PLANES    = 30


def _face_ids_in_prompt(prompt: str) -> Set[str]:
    """Return the set of face IDs (e.g. 'f49', 'f0') explicitly named in the prompt."""
    return {m.lower() for m in re.findall(r'\bf\d+\b', prompt, re.IGNORECASE)}


def _enrich_features(features: dict) -> dict:
    """Enrich feature representations so LLMs have clear radius, diameter, and dimensions."""
    enriched = dict(features)
    if "cylinders" in enriched:
        new_cyls = []
        for c in enriched["cylinders"]:
            c_dict = dict(c)
            r = float(c.get("radius_mm", 0.0))
            c_dict["diameter_mm"] = round(r * 2.0, 4)
            new_cyls.append(c_dict)
        enriched["cylinders"] = new_cyls
    return enriched




_DIA_WORD = r"(?:\bdiameter\b|\bdia\b|\bbore\b|ø)"
_SHRINK_WORDS = r"\b(?:shorten|shorter|thinner|reduce|shrink|decrease|trim|lower)\b"
_GROW_WORDS = r"\b(?:lengthen|longer|extend|thicker|taller|increase|grow|expand|higher)\b"


def _validate_and_guard_actions(commands: List[dict], prompt: str, features: dict) -> List[dict]:
    """Correct the most common LLM slips before anything is executed.

    1. Diameter given as radius: the prompt states "diameter X" and the LLM
       returned new_radius = X.
    2. Relative changes ("increase the diameter by 2 mm"): the LLM returned the
       delta itself, or changed the size in the wrong direction.
    3. Extrusion direction: "thinner"/"shorter" must cut, "thicker"/"longer" must add.
    """
    text = edit_rules.strip_context(prompt).lower()
    cyls_map = {c["id"]: c for c in features.get("cylinders", [])}
    size = edit_rules._size(text)
    change = edit_rules._relative(text)
    guarded = []

    for cmd in commands:
        if not isinstance(cmd, dict):
            continue
        cmd = dict(cmd)
        action = cmd.get("action")

        if action == "resize_hole" and cmd.get("face_id") in cyls_map:
            curr_r = float(cyls_map[cmd["face_id"]].get("radius_mm", 0.0))
            new_r = float(cmd.get("new_radius", curr_r))

            if size and size[0] == "diameter" and change is None and abs(new_r - size[1]) < 1e-3:
                logger.info(f"[Guard] {cmd['face_id']}: diameter {size[1]} was given as radius; halving")
                new_r = size[1] / 2

            if change is not None:
                if re.search(_DIA_WORD, text):
                    delta_r = change / 2
                else:
                    delta_r = change
                expected = curr_r + delta_r
                wrong_direction = (change > 0) != (new_r > curr_r)
                used_delta = min(abs(new_r - abs(change)), abs(new_r - abs(delta_r))) < 1e-3
                if abs(new_r - expected) > 1e-3 and (wrong_direction or used_delta):
                    logger.info(f"[Guard] {cmd['face_id']}: relative change, new_radius {new_r} -> {expected}")
                    new_r = expected

            cmd["new_radius"] = round(new_r, 6)

        elif action == "extrude_face":
            dist = float(cmd.get("distance", 0.0))
            shrink = bool(re.search(_SHRINK_WORDS, text))
            grow = bool(re.search(_GROW_WORDS, text))
            if shrink and not grow and dist > 0:
                logger.info(f"[Guard] extrude distance {dist} -> {-dist} (shrink request)")
                cmd["distance"] = -dist
            elif grow and not shrink and dist < 0:
                logger.info(f"[Guard] extrude distance {dist} -> {-dist} (grow request)")
                cmd["distance"] = -dist

        guarded.append(cmd)

    return guarded


_PROVIDER_LABELS = {"gemini": "Gemini", "ollama": "Qwen (Ollama)"}
_SIMPLE_EXAMPLES = (
    "Simple edits work without AI, for example: \"make the hole 8 mm diameter\", "
    "\"remove the hole\", \"make the plate 5 mm thicker\", "
    "\"move the hole to the centre\", \"add a 6 mm hole at (15, 10)\"."
)


def execute_edit_from_prompt(step_path: str, prompt: str, pre_analyzed_features: dict = None, provider: str = 'gemini') -> Dict[str, Any]:
    logger.info(f"[Pipeline] execute_edit_from_prompt: prompt={prompt!r}, step={step_path}")

    features = pre_analyzed_features or step_analyzer.analyze(step_path)
    features = _enrich_features(features)
    all_cyls   = features.get("cylinders", [])
    all_planes = features.get("planes", [])
    face_count = features.get("face_count", 0)
    logger.info(f"[Pipeline] Features: {face_count} faces, {len(all_cyls)} cylinders, {len(all_planes)} planes")

    # 1. Clear, simple prompts are interpreted exactly, without an LLM call.
    commands = edit_rules.interpret(prompt, features)
    if commands:
        interpreted_by = "rules"
        logger.info(f"[Pipeline] Interpreted without LLM: {commands}")
    else:
        interpreted_by = _PROVIDER_LABELS.get(provider, provider)
        groups = edit_rules.describe_groups(edit_rules.feature_groups(features))
        named_ids = _face_ids_in_prompt(prompt)
        if named_ids:
            simplified_features = {
                "bounding_box": features.get("bounding_box", {}),
                "holes_and_bosses": [g for g in groups if named_ids & set(g["all_face_ids"])],
                "cylinders": [c for c in all_cyls if c["id"] in named_ids],
                "planes": [p for p in all_planes if p["id"] in named_ids],
                "summary": features.get("summary", ""),
                "_note": f"Showing only the face(s) named in the prompt out of {face_count} total.",
            }
        else:
            simplified_features = {
                "bounding_box": features.get("bounding_box", {}),
                "holes_and_bosses": groups[:_MAX_LLM_CYLINDERS],
                "cylinders": all_cyls[:_MAX_LLM_CYLINDERS],
                "planes": all_planes[:_MAX_LLM_PLANES],
                "summary": features.get("summary", ""),
            }
            if len(all_cyls) > _MAX_LLM_CYLINDERS or len(all_planes) > _MAX_LLM_PLANES:
                simplified_features["_note"] = (
                    f"Model has {face_count} faces; only the first {_MAX_LLM_CYLINDERS} cylinders "
                    f"and {_MAX_LLM_PLANES} planes are listed."
                )
        try:
            commands = _get_action_from_llm(prompt, simplified_features, provider=provider)
        except ValueError as e:
            raise ValueError(f"{e} {_SIMPLE_EXAMPLES}") from None
        logger.info(f"[Pipeline] LLM actions: {commands}")
        commands = [c for c in commands if isinstance(c, dict) and c.get("action")]
        if not commands:
            raise ValueError(
                "This request could not be turned into a supported edit (resize, move or remove "
                "a hole or boss, push or pull a flat face, round or bevel edges, add a cylinder, cone or hole). "
                + _SIMPLE_EXAMPLES
            )
        commands = _validate_and_guard_actions(commands, prompt, features)

    logger.info(f"[Pipeline] Actions to execute: {commands}")
    result = execute_action(step_path, commands, features)
    result["interpreted_by"] = interpreted_by
    result["actions"] = commands
    return result


def _fmt(value: float) -> str:
    return f"{value:.3f}".rstrip("0").rstrip(".")


def _fmt_point(point) -> str:
    return "(" + ", ".join(_fmt(float(v)) for v in point) + ")"


def _signature(workplane: "cq.Workplane") -> tuple:
    """Volume, bounding box and centre of mass, for detecting edits that changed nothing."""
    solids = workplane.solids().vals()
    if not solids:
        return (len(solids),)
    shape = cq.Compound.makeCompound(solids)
    bb = shape.BoundingBox()
    centre = cq.Shape.centerOfMass(shape)
    return (len(solids), round(sum(s.Volume() for s in solids), 3),
            round(bb.xmin, 3), round(bb.ymin, 3), round(bb.zmin, 3),
            round(bb.xmax, 3), round(bb.ymax, 3), round(bb.zmax, 3),
            round(centre.x, 3), round(centre.y, 3), round(centre.z, 3))


def _face_index(face_id: Any, face_total: int) -> int:
    try:
        idx = int(str(face_id).lower().replace("f", ""))
    except ValueError:
        raise ValueError(f"Invalid face_id format: {face_id!r}")
    if idx < 0 or idx >= face_total:
        raise ValueError(f"Face {face_id} does not exist (the model has faces f0-f{face_total - 1}).")
    return idx


def _feature_name(span: Dict[str, Any]) -> str:
    return "hole" if span["is_hole"] else "boss"


def execute_action(step_path: str, commands: List[dict], original_features: dict) -> Dict[str, Any]:
    logger.info(f"[Execute] Loading STEP for edit: {step_path}")
    try:
        model = cq.importers.importStep(step_path)
    except Exception as e:
        logger.error(f"[Execute] STEP import failed: {e}", exc_info=True)
        raise ValueError(f"Failed to load STEP for editing: {e}")

    # Face IDs refer to the original model, so keep its faces for lookups.
    faces = model.faces().vals()
    logger.info(f"[Execute] STEP loaded. Total faces in model: {len(faces)}")

    raw_shape = model.val().wrapped
    try:
        current_model = cq.Workplane(cq.Solid(raw_shape))
    except Exception as e:
        logger.warning(f"[Execute] cq.Solid() failed ({e}) - treating as Compound/assembly")
        current_model = model
    before = _signature(current_model)

    summary: List[str] = []
    planes = {p["id"]: p for p in original_features.get("planes", [])}

    # Removals all refer to the untouched original faces, so do them together, first.
    removals = [c for c in commands if c.get("action") == "defeature"]
    others = [c for c in commands if c.get("action") != "defeature"]

    if removals:
        if len(faces) > 300:
            raise ValueError(
                f"Removing features is not supported on models with {len(faces)} faces (limit 300)."
            )
        indices, fillable, names, only_cylinders = set(), [], [], True
        for command in removals:
            ids = command.get("face_ids") or [command.get("face_id")]
            for fid in ids:
                idx = _face_index(fid, len(faces))
                indices.add(idx)
                try:
                    span = _cylinder_span(faces, idx)
                    indices.update(span["indices"])
                    if span not in fillable:
                        fillable.append(span)
                    names.append(f"{_feature_name(span)} {command.get('face_id')} "
                                 f"(Ø{_fmt(span['radius'] * 2)} mm)")
                except ValueError:
                    only_cylinders = False
                    names.append(f"face {fid}")
        names = list(dict.fromkeys(names))

        remove_list = TopTools_ListOfShape()
        for idx in sorted(indices):
            remove_list.Append(faces[idx].wrapped)
        healed = None
        try:
            api = BRepAlgoAPI_Defeaturing()
            api.SetShape(current_model.val().wrapped)
            api.AddFacesToRemove(remove_list)
            api.SetRunParallel(True)
            api.Build()
            if api.IsDone():
                healed = api.Shape()
        except Exception as e:
            logger.warning(f"[Execute] Defeaturing raised: {e}")

        if healed is not None:
            try:
                current_model = cq.Workplane(cq.Solid(healed))
            except Exception:
                current_model = cq.Workplane().newObject([cq.Shape.cast(healed)])
        elif only_cylinders and fillable and all(s["is_hole"] for s in fillable):
            # Plain holes can still be removed by filling them with material.
            for span in fillable:
                current_model = _isolated_modify_cylinder(
                    current_model, span, span["radius"], cq.Vector(0, 0, 0), fill=True)
        else:
            raise ValueError(
                f"Could not remove {', '.join(names)}. The surrounding geometry is too complex "
                "for automatic removal."
            )
        summary.append("Removed " + ", ".join(names))

    for cmd_idx, command in enumerate(others):
        action = command.get("action")
        face_id = command.get("face_id", "")
        logger.info(f"[Execute] Command {cmd_idx + 1}/{len(others)}: {command}")

        if action == "extrude_face":
            idx = _face_index(face_id, len(faces))
            distance = float(command.get("distance", 0))
            if distance == 0:
                continue
            target_face = _find_current_face(current_model, faces[idx])
            if target_face.geomType() != "PLANE":
                raise ValueError(f"Face {face_id} is not flat, so it cannot be pushed or pulled.")
            try:
                cq_face = cq.Face(target_face.wrapped)
                norm = cq_face.normalAt()
                prism_api = BRepPrimAPI_MakePrism(
                    cq_face.wrapped, gp_Vec(norm.x * distance, norm.y * distance, norm.z * distance))
                if not prism_api.IsDone():
                    raise ValueError("Failed to construct prism from face.")
                tool = cq.Workplane(cq.Solid(prism_api.Shape()))
                current_model = current_model.union(tool) if distance > 0 else current_model.cut(tool)
            except Exception as e:
                logger.error(f"Face extrude failed: {e}")
                raise ValueError(f"Failed to push/pull face {face_id}: {e}")
            side = planes.get(face_id, {}).get("side")
            label = f"{side} face {face_id}" if side else f"face {face_id}"
            summary.append(f"{'Pulled' if distance > 0 else 'Pushed'} {label} "
                           f"{'out' if distance > 0 else 'in'} by {_fmt(abs(distance))} mm")

        elif action in ("resize_hole", "reposition"):
            idx = _face_index(face_id, len(faces))
            current_faces = current_model.faces().vals()
            current = _find_current_face(current_model, faces[idx])
            current_idx = next((i for i, f in enumerate(current_faces) if f.isSame(current)), None)
            span = (_cylinder_span(current_faces, current_idx) if current_idx is not None
                    else _cylinder_span(faces, idx))
            new_radius = float(command.get("new_radius", span["radius"]))
            if new_radius <= 0:
                raise ValueError("The new radius must be greater than 0.")

            delta = cq.Vector(0, 0, 0)
            new_loc = command.get("new_location")
            if action == "reposition" and not new_loc:
                raise ValueError("Moving a feature needs a target location [x, y, z].")
            if new_loc:
                if len(new_loc) != 3:
                    raise ValueError("The target location must be [x, y, z].")
                delta = cq.Vector(*[float(v) for v in new_loc]) - span["origin"]
                # Sliding a hole along its own axis changes nothing useful; keep it sideways only.
                delta = delta - span["axis"] * delta.dot(span["axis"])
                if delta.Length > 1e-6 and span["hollow_boss"]:
                    raise ValueError("Moving a hollow boss or tube is not supported.")

            if delta.Length <= 1e-6 and abs(new_radius - span["radius"]) <= 1e-6:
                summary.append(f"{_feature_name(span).capitalize()} {face_id} is already "
                               f"Ø{_fmt(new_radius * 2)} mm at that position")
                continue

            current_model = _isolated_modify_cylinder(current_model, span, new_radius, delta)
            parts = []
            if abs(new_radius - span["radius"]) > 1e-6:
                parts.append(f"diameter {_fmt(span['radius'] * 2)} → {_fmt(new_radius * 2)} mm")
            if delta.Length > 1e-6:
                start = span["base"] + span["axis"] * (span["height"] / 2)
                parts.append(f"moved from {_fmt_point(start.toTuple())} to "
                             f"{_fmt_point((start + delta).toTuple())}")
            summary.append(f"{_feature_name(span).capitalize()} {face_id}: " + ", ".join(parts))

        elif action in ("create_cylinder", "create_cone"):
            loc = [float(v) for v in command.get("location", [0.0, 0.0, 0.0])]
            axis = [float(v) for v in command.get("axis", [0.0, 0.0, 1.0])]
            height = float(command.get("height", 10.0))
            is_hole = bool(command.get("is_hole", False))
            if len(loc) != 3 or len(axis) != 3 or not any(axis):
                raise ValueError(f"{action}: location and axis must be [x, y, z].")
            if action == "create_cylinder":
                radius, top_r, feat = float(command.get("radius", 5.0)), 0.0, "cylinder"
            else:
                radius = float(command.get("base_radius", 5.0))
                top_r, feat = float(command.get("top_radius", 0.0)), "cone"
            if radius <= 0 or height <= 0:
                raise ValueError(f"{action}: radius and height must be greater than 0.")
            current_model = _isolated_create(
                current_model, loc=loc, axis=axis, radius=radius, height=height,
                is_hole=is_hole, feat_type=feat, top_radius=top_r)
            what = ("hole" if is_hole else "boss") if feat == "cylinder" else ("conical hole" if is_hole else "cone")
            summary.append(f"Added Ø{_fmt(radius * 2)} mm {what} at {_fmt_point(loc[:2])}"
                           + ("" if is_hole else f", {_fmt(float(command.get('display_height', height)))} mm tall"))

        elif action in ("fillet_edges", "chamfer_edges"):
            kind = action.split("_")[0]
            size = float(command.get("size", 0))
            scope = str(command.get("edges", "all")).lower()
            if size <= 0:
                raise ValueError(f"The {kind} size must be greater than 0.")
            if scope not in ("all", "top", "bottom", "vertical", "face"):
                raise ValueError(f"Unknown edge selection: {scope!r}.")
            center = None
            if scope == "face":
                idx = _face_index(face_id, len(faces))
                center = _find_current_face(current_model, faces[idx]).Center().toTuple()
            current_model = _isolated_edge_treatment(current_model, kind, size, scope, center)
            where = f"edges of {face_id}" if scope == "face" else f"{scope} edges"
            summary.append(f"Applied a {_fmt(size)} mm {kind} to the {where}" if scope != "all"
                           else f"Applied a {_fmt(size)} mm {kind} to all edges")

        else:
            raise ValueError(f"Unsupported action: {action}")

    after = _signature(current_model)
    if after == before:
        raise ValueError(
            "The edit did not change the model. " + (" ".join(summary) if summary else
            "Check the face, size or position in the prompt.")
        )
    if len(after) > 1 and after[0] > before[0]:
        raise ValueError(
            "The edit would leave separate, unconnected pieces (for example a boss placed "
            "off the part, or a cut that splits it). Check the position and size."
        )

    out_filename = f"edited_{uuid.uuid4().hex[:8]}.step"
    config.STEP_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = config.STEP_OUTPUT_DIR / out_filename
    logger.info(f"[Execute] All commands done. Exporting to {out_path}")
    try:
        cq.exporters.export(current_model, str(out_path))
    except Exception as e:
        logger.error(f"[Execute] STEP export failed: {e}", exc_info=True)
        raise ValueError(f"Failed to export edited STEP file: {e}")
    try:
        geometry = check_step(out_path)
    except GeometryError as e:
        out_path.unlink(missing_ok=True)
        raise ValueError(f"The edit produced unusable geometry: {e}")
    logger.info(f"[Execute] Export complete: {out_path}; {summary}")

    return {
        "status": "success",
        "step_file": str(out_path),
        "summary": summary,
        "geometry": geometry,
    }


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python step_executor.py <file.step> <prompt>")
        sys.exit(1)
    print(execute_edit_from_prompt(sys.argv[1], sys.argv[2]))
