import math
import os
import re
import sys
import json
import logging
import subprocess
import tempfile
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

from step_editor import step_analyzer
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
if cq.Vector(*p['delta']).Length < 1e-9:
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
    for face in faces:
        other = describe(face)
        if other is None:
            continue
        offset = other["origin"] - origin
        if (abs(abs(other["axis"].dot(axis)) - 1) > 1e-6
                or (offset - axis * offset.dot(axis)).Length > 1e-3):
            continue
        sign = 1 if other["axis"].dot(axis) > 0 else -1
        ends = sorted(offset.dot(axis) + sign * v for v in other["v"])
        coaxial.append({**other, "start": ends[0], "end": ends[1]})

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
    }


def _isolated_modify_cylinder(
    current_model: "cq.Workplane",
    span: Dict[str, Any],
    new_radius: float,
    delta: "cq.Vector",
    timeout: int = 120,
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
            'is_hole': span['is_hole'], 'tol': 0.01,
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
   - "extrude_face" takes "distance" in mm.
   - Positive distance pushes outward (adds material / makes block longer/taller).
   - Negative distance pushes inward (cuts material / makes block shorter/thinner).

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


def _validate_and_guard_actions(commands: List[dict], prompt: str, features: dict) -> List[dict]:
    """
    Deterministic post-processing guard against LLM hallucination in CAD edits:
    1. Diameter vs. Radius correction:
       If the prompt explicitly mentions 'diameter', 'dia', or 'bore' with a value X,
       and the LLM set new_radius = X (forgetting that radius = diameter / 2),
       auto-correct new_radius to X / 2.0.
    2. Relative delta correction:
       If the prompt specifies a delta like 'increase by 2mm' or 'enlarge by 1.5mm',
       and the LLM set new_radius equal to the delta value rather than current + delta,
       auto-correct new_radius to current_radius + delta.
    3. Planar Extrusion sign enforcement:
       If the prompt specifies reduction/shortening/cutting and distance > 0, negate it.
       If the prompt specifies lengthening/extension/adding and distance < 0, make it positive.
    """
    guarded = []
    cyls_map = {c["id"]: c for c in features.get("cylinders", [])}

    for cmd in commands:
        if not isinstance(cmd, dict):
            continue
        cmd_copy = dict(cmd)
        action = cmd_copy.get("action")
        face_id = cmd_copy.get("face_id")

        if action == "resize_hole" and face_id in cyls_map:
            cyl = cyls_map[face_id]
            curr_r = float(cyl.get("radius_mm", 0.0))
            new_r = float(cmd_copy.get("new_radius", curr_r))

            # Guard 1: Stated Diameter Mixup (e.g., prompt says "10mm diameter" and LLM set new_radius=10.0)
            dia_match = re.search(r'(?:diameter|dia|bore)\s*(?:is|of|=|:|\s)?\s*([0-9]+(?:\.[0-9]+)?)', prompt, re.I)
            if dia_match:
                stated_dia = float(dia_match.group(1))
                if abs(new_r - stated_dia) < 1e-3 and stated_dia > 0:
                    corrected_r = round(stated_dia / 2.0, 4)
                    logger.info(
                        f"[Guard] Corrected diameter->radius for {face_id}: prompt specified dia {stated_dia}mm, "
                        f"adjusting new_radius from {new_r}mm to {corrected_r}mm"
                    )
                    cmd_copy["new_radius"] = corrected_r
                    new_r = corrected_r

            # Guard 2: Relative Delta (Increase / Decrease by X)
            inc_match = re.search(r'\b(?:increase|enlarge|expand|grow|widen|bigger)\b.*?\b(?:by\s+)?([0-9]+(?:\.[0-9]+)?)\s*(?:mm)?\b', prompt, re.I)
            dec_match = re.search(r'\b(?:decrease|shrink|narrow|reduce|smaller)\b.*?\b(?:by\s+)?([0-9]+(?:\.[0-9]+)?)\s*(?:mm)?\b', prompt, re.I)
            is_dia_delta = bool(re.search(r'\b(?:diameter|dia|bore)\b', prompt, re.I))

            if inc_match:
                delta_val = float(inc_match.group(1))
                delta_r = delta_val / 2.0 if is_dia_delta else delta_val
                # If LLM returned the delta as the absolute radius, or failed to increase:
                if abs(new_r - delta_val) < 1e-3 or abs(new_r - delta_r) < 1e-3 or new_r <= curr_r:
                    corrected_r = round(curr_r + delta_r, 4)
                    logger.info(
                        f"[Guard] Corrected relative increase for {face_id}: current_r={curr_r}mm, delta={delta_r}mm, "
                        f"updating new_radius from {new_r}mm to {corrected_r}mm"
                    )
                    cmd_copy["new_radius"] = corrected_r

            elif dec_match:
                delta_val = float(dec_match.group(1))
                delta_r = delta_val / 2.0 if is_dia_delta else delta_val
                if abs(new_r - delta_val) < 1e-3 or abs(new_r - delta_r) < 1e-3 or new_r >= curr_r:
                    corrected_r = max(0.1, round(curr_r - delta_r, 4))
                    logger.info(
                        f"[Guard] Corrected relative decrease for {face_id}: current_r={curr_r}mm, delta={delta_r}mm, "
                        f"updating new_radius from {new_r}mm to {corrected_r}mm"
                    )
                    cmd_copy["new_radius"] = corrected_r

        elif action == "extrude_face":
            dist = float(cmd_copy.get("distance", 0.0))
            is_shrink = bool(re.search(r'\b(?:shorten|reduce|shrink|cut|decrease|remove|trim)\b', prompt, re.I))
            is_expand = bool(re.search(r'\b(?:lengthen|extend|grow|increase|add|expand|longer|taller)\b', prompt, re.I))
            if is_shrink and dist > 0:
                logger.info(f"[Guard] Corrected extrude_face distance to negative for shrinkage: {dist} -> {-dist}")
                cmd_copy["distance"] = -dist
            elif is_expand and dist < 0:
                logger.info(f"[Guard] Corrected extrude_face distance to positive for expansion: {dist} -> {abs(dist)}")
                cmd_copy["distance"] = abs(dist)

        guarded.append(cmd_copy)

    return guarded


def execute_edit_from_prompt(step_path: str, prompt: str, pre_analyzed_features: dict = None, provider: str = 'gemini') -> Dict[str, Any]:
    logger.info(f"[Pipeline] execute_edit_from_prompt: prompt={prompt!r}, step={step_path}")

    if pre_analyzed_features:
        logger.info("[Pipeline] Using pre-analyzed features (skipping re-analysis)")
        features = pre_analyzed_features
    else:
        logger.info("[Pipeline] No pre-analyzed features -- running step_analyzer.analyze()")
        features = step_analyzer.analyze(step_path)

    features = _enrich_features(features)
    all_cyls   = features.get("cylinders", [])
    all_planes = features.get("planes", [])
    face_count = features.get("face_count", 0)
    logger.info(
        f"[Pipeline] Features: {face_count} total faces, "
        f"{len(all_cyls)} cylinders, {len(all_planes)} planes"
    )

    named_ids = _face_ids_in_prompt(prompt)
    logger.info(f"[Pipeline] Face IDs in prompt: {named_ids or '(none - natural language)'}")

    if named_ids:
        cyls_ctx   = [c for c in all_cyls   if c["id"] in named_ids]
        planes_ctx = [p for p in all_planes if p["id"] in named_ids]
        logger.info(
            f"[Pipeline] Named-ID mode: found {len(cyls_ctx)} cyl(s) and "
            f"{len(planes_ctx)} plane(s) matching {named_ids}"
        )
        if not cyls_ctx and not planes_ctx:
            logger.warning(
                f"[Pipeline] WARNING: face ID(s) {named_ids} were not found in "
                f"cylinders or planes. The face may be a cone/torus/other type. "
                f"Available cylinder IDs: {[c['id'] for c in all_cyls[:20]]} ..."
            )
        simplified_features = {
            "bounding_box": features.get("bounding_box", {}),
            "cylinders":    cyls_ctx,
            "planes":       planes_ctx,
            "summary":      features.get("summary", ""),
            "_note":        f"Showing only the {len(named_ids)} face(s) named in the prompt out of {face_count} total.",
        }
    else:
        truncated = len(all_cyls) > _MAX_LLM_CYLINDERS or len(all_planes) > _MAX_LLM_PLANES
        simplified_features = {
            "bounding_box": features.get("bounding_box", {}),
            "cylinders":    all_cyls[:_MAX_LLM_CYLINDERS],
            "planes":       all_planes[:_MAX_LLM_PLANES],
            "summary":      features.get("summary", ""),
        }
        if truncated:
            simplified_features["_note"] = (
                f"Model has {face_count} total faces. "
                f"Showing first {_MAX_LLM_CYLINDERS} cylinders and "
                f"{_MAX_LLM_PLANES} planes only."
            )
        logger.info(
            f"[Pipeline] Natural-language mode: sending "
            f"{len(simplified_features['cylinders'])} cyls / "
            f"{len(simplified_features['planes'])} planes to LLM"
        )

    commands = _get_action_from_llm(prompt, simplified_features, provider=provider)
    logger.info(f"[Pipeline] LLM determined raw actions: {commands}")

    # Guard and validate actions against dimensional hallucinations
    guarded_commands = _validate_and_guard_actions(commands, prompt, features)
    logger.info(f"[Pipeline] Guarded actions to execute: {guarded_commands}")

    return execute_action(step_path, guarded_commands, features)


def execute_action(step_path: str, commands: List[dict], original_features: dict) -> Dict[str, Any]:
    logger.info(f"[Execute] Loading STEP for edit: {step_path}")
    try:
        model = cq.importers.importStep(step_path)
    except Exception as e:
        logger.error(f"[Execute] STEP import failed: {e}", exc_info=True)
        raise ValueError(f"Failed to load STEP for editing: {e}")

    # We must fetch the original faces before modifying the topology!
    faces = model.faces().vals()
    logger.info(f"[Execute] STEP loaded. Total faces in model: {len(faces)}")

    # Handle both single-Solid and Compound (multi-body assembly) STEP files.
    raw_shape = model.val().wrapped
    try:
        current_model = cq.Workplane(cq.Solid(raw_shape))
        logger.info("[Execute] Model wrapped as single Solid")
    except Exception as e:
        logger.warning(f"[Execute] cq.Solid() failed ({e}) - treating as Compound/assembly")
        current_model = model

    # Actions that reference an existing face by ID
    _FACE_TARGETED = {"resize_hole", "defeature", "extrude_face", "reposition"}

    for cmd_idx, command in enumerate(commands):
        action = command.get("action")
        face_id = command.get("face_id", "")
        logger.info(f"[Execute] Command {cmd_idx+1}/{len(commands)}: action={action!r}, face_id={face_id!r}, params={command}")

        target_face = None
        idx = -1
        if action in _FACE_TARGETED:
            if not face_id:
                raise ValueError(f"Action '{action}' requires a face_id.")
            try:
                idx = int(face_id.replace("f", ""))
            except ValueError:
                raise ValueError(f"Invalid face_id format: {face_id!r}")
            if idx < 0 or idx >= len(faces):
                raise ValueError(
                    f"Face ID {idx} out of bounds (model has {len(faces)} faces, "
                    f"valid range: f0-f{len(faces)-1})."
                )
            logger.info(f"[Execute] face_id={face_id!r} -> index {idx} of {len(faces)}")
            target_face = faces[idx]
        
        # Handle Extrude directly (no defeaturing needed)
        if action == "extrude_face":
            distance = float(command.get("distance", 0))
            if distance == 0:
                continue
                
            try:
                cq_face = cq.Face(target_face.wrapped)
                norm = cq_face.normalAt()
                vec = gp_Vec(norm.x * distance, norm.y * distance, norm.z * distance)
                
                prism_api = BRepPrimAPI_MakePrism(cq_face.wrapped, vec)
                if not prism_api.IsDone():
                    raise ValueError("Failed to construct prism from face.")
                    
                extruded_solid = cq.Solid(prism_api.Shape())
                wp_tool = cq.Workplane(extruded_solid)
                
                if distance > 0:
                    current_model = current_model.union(wp_tool)
                else:
                    current_model = current_model.cut(wp_tool)
                    
            except Exception as e:
                logger.error(f"Face extrude failed: {e}")
                raise ValueError(f"Failed to extrude face {face_id}. Overlapping topology issues?")
                
        elif action in ("resize_hole", "reposition"):
            span = _cylinder_span(faces, idx)

            new_radius = float(command.get("new_radius", span["radius"]))
            if new_radius <= 0:
                raise ValueError("new_radius must be greater than 0.")

            delta = cq.Vector(0, 0, 0)
            new_loc = command.get("new_location")
            if action == "reposition" and not new_loc:
                raise ValueError("reposition requires 'new_location': [x, y, z]")
            if new_loc:
                if len(new_loc) != 3:
                    raise ValueError("'new_location' must be [x, y, z]")
                delta = cq.Vector(*[float(v) for v in new_loc]) - span["origin"]
                if delta.Length > 1e-6 and span["hollow_boss"]:
                    raise ValueError("Moving a hollow boss or tube is not supported.")

            if delta.Length <= 1e-6 and abs(new_radius - span["radius"]) <= 1e-6:
                logger.info(f"[Execute] {face_id}: nothing to change")
                continue

            logger.info(
                f"[Execute] Cylinder {face_id}: r {span['radius']} -> {new_radius}, "
                f"move {delta.toTuple()}, length {span['height']:.3f}, is_hole={span['is_hole']}"
            )
            current_model = _isolated_modify_cylinder(current_model, span, new_radius, delta)

        elif action == "create_cylinder":
            loc     = command.get("location", [0.0, 0.0, 0.0])
            axis    = command.get("axis", [0.0, 0.0, 1.0])
            radius  = float(command.get("radius", 5.0))
            height  = float(command.get("height", 10.0))
            is_hole = bool(command.get("is_hole", False))

            if radius <= 0 or height <= 0:
                raise ValueError("create_cylinder: radius and height must be > 0")

            logger.info(
                f"[Execute] Creating cylinder: r={radius}, h={height}, "
                f"loc={loc}, axis={axis}, is_hole={is_hole}"
            )
            current_model = _isolated_create(
                current_model,
                loc=loc, axis=axis, radius=radius, height=height,
                is_hole=is_hole, feat_type='cylinder',
            )
            logger.info("[Execute] create_cylinder completed")

        elif action == "create_cone":
            loc        = command.get("location", [0.0, 0.0, 0.0])
            axis       = command.get("axis", [0.0, 0.0, 1.0])
            base_r     = float(command.get("base_radius", 5.0))
            top_r      = float(command.get("top_radius", 0.0))
            height     = float(command.get("height", 10.0))
            is_hole    = bool(command.get("is_hole", False))

            if base_r <= 0 or height <= 0:
                raise ValueError("create_cone: base_radius and height must be > 0")

            logger.info(
                f"[Execute] Creating cone: base_r={base_r}, top_r={top_r}, h={height}, "
                f"loc={loc}, axis={axis}, is_hole={is_hole}"
            )
            current_model = _isolated_create(
                current_model,
                loc=loc, axis=axis, radius=base_r, height=height,
                is_hole=is_hole, feat_type='cone', top_radius=top_r,
            )
            logger.info("[Execute] create_cone completed")

        elif action == "defeature":
            # Pure remove — still uses BRepAlgoAPI_Defeaturing but only when
            # the user explicitly requests a complete feature removal.
            face_count_total = len(faces)
            if face_count_total > 300:
                raise ValueError(
                    f"Pure defeature is not supported on models with "
                    f"{face_count_total} faces (limit 300) -- the OCC "
                    "defeaturing kernel is unreliable at that complexity."
                )
            try:
                shape_to_remove = target_face.wrapped
                remove_list = TopTools_ListOfShape()
                remove_list.Append(shape_to_remove)
                solid = current_model.val().wrapped
                api = BRepAlgoAPI_Defeaturing()
                api.SetShape(solid)
                api.AddFacesToRemove(remove_list)
                api.SetRunParallel(True)
                api.Build()
                if not api.IsDone():
                    raise ValueError(
                        "OpenCASCADE Defeaturing API failed. "
                        "Geometry may be too complex."
                    )
                healed_solid = api.Shape()
            except Exception as e:
                logger.error(f"Defeaturing failed on face {face_id}: {e}")
                raise ValueError(
                    f"Could not remove face {face_id}. "
                    "It may be modified, intersecting, or the solid is too complex."
                )
            try:
                current_model = cq.Workplane(cq.Solid(healed_solid))
            except Exception:
                current_model = cq.Workplane().newObject(
                    [cq.Shape.cast(healed_solid)]
                )

        else:
            raise ValueError(f"Unsupported action: {action}")
    
    import uuid
    out_filename = f"edited_{uuid.uuid4().hex[:8]}.step"
    out_path = config.STEP_OUTPUT_DIR / out_filename
    config.STEP_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    logger.info(f"[Execute] All commands done. Exporting to {out_path}")
    try:
        cq.exporters.export(current_model, str(out_path))
    except Exception as e:
        logger.error(f"[Execute] STEP export failed: {e}", exc_info=True)
        raise ValueError(f"Failed to export edited STEP file: {e}")
    try:
        check_step(out_path)
    except GeometryError as e:
        out_path.unlink(missing_ok=True)
        raise ValueError(f"The edit produced unusable geometry: {e}")
    logger.info(f"[Execute] Export complete: {out_path}")
    
    return {
        "status": "success",
        "step_file": str(out_path)
    }

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python step_executor.py <file.step> <prompt>")
        sys.exit(1)
    res = execute_edit_from_prompt(sys.argv[1], sys.argv[2])
    print(res)
