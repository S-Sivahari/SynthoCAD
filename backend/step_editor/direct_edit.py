"""Apply Parameters-panel changes straight to the STEP geometry (no LLM).

Supported changes:
  * cylindrical faces (holes, bosses): radius and axis location
  * planar faces: movement along the face normal, and width/height changes,
    which move the neighbouring side face
"""
import os
from typing import Any, Dict, List, Tuple

import cadquery as cq

from step_editor import step_analyzer
from step_editor.step_executor import execute_action

_TOL = 1e-3
_AXES = "xyz"


def _plane_faces(model) -> List[Tuple[int, "cq.Face", tuple]]:
    """(index, face, outward normal) for every planar face of the model."""
    return [
        (i, face, face.normalAt().toTuple())
        for i, face in enumerate(model.faces().vals())
        if face.geomType() == "PLANE"
    ]


def _dot(a, b) -> float:
    return sum(x * y for x, y in zip(a, b))


def _find_faces(faces, normal, offset):
    """Planar faces with the given outward normal lying at the given offset."""
    return [
        (i, face) for i, face, n in faces
        if _dot(n, normal) > 1 - 1e-6 and abs(_dot(face.Center().toTuple(), normal) - offset) < _TOL
    ]


def _plane_movements(model, face_id: str, update: Dict[str, Any], original: Dict[str, Any]):
    """Translate one planar-face update into (normal, offset, distance, anchor) moves."""
    faces = _plane_faces(model)
    match = next(((f, n) for i, f, n in faces if f"f{i}" == face_id), None)
    if match is None:
        raise ValueError(f"{face_id} is not a planar face of this model.")
    face, normal = match
    moves = []

    if "location" in update:
        delta = [float(new) - old for new, old in zip(update["location"], original["location"])]
        distance = _dot(delta, normal)
        sideways = [d - distance * n for d, n in zip(delta, normal)]
        if any(abs(v) > _TOL for v in sideways):
            raise ValueError(
                f"{face_id}: a flat face can only be moved along its normal "
                f"{[round(v, 3) for v in normal]}."
            )
        if abs(distance) > _TOL:
            center = face.Center().toTuple()
            moves.append((normal, _dot(center, normal), distance, center))

    if "dims" in update:
        normal_axis = max(range(3), key=lambda i: abs(normal[i]))
        if abs(normal[normal_axis]) < 1 - 1e-6:
            raise ValueError(f"{face_id}: only axis-aligned faces can be resized. Use the Edit prompt instead.")
        bb = face.BoundingBox()
        extents = [getattr(bb, f"{a}len") for a in _AXES]
        # Same ordering as step_analyzer: largest extent first, ties in x, y, z order.
        in_plane = sorted(
            (i for i in range(3) if i != normal_axis),
            key=lambda i: round(extents[i], 4), reverse=True,
        )
        for axis, new_size in zip(in_plane, update["dims"]):
            distance = float(new_size) - extents[axis]
            if abs(distance) <= _TOL:
                continue
            for sign, edge in ((1, f"{_AXES[axis]}max"), (-1, f"{_AXES[axis]}min")):
                side_normal = tuple(float(sign) if i == axis else 0.0 for i in range(3))
                offset = sign * getattr(bb, edge)
                if _find_faces(faces, side_normal, offset):
                    moves.append((side_normal, offset, distance, None))
                    break
            else:
                raise ValueError(
                    f"{face_id}: no flat side face bounds its {_AXES[axis].upper()} size. "
                    "Use the Edit prompt instead."
                )
    return moves


def apply_parameter_updates(step_path: str, updates: List[Dict[str, Any]]) -> str:
    """Apply *updates* to the model at *step_path* and return the new STEP path.

    Raises:
        ValueError: a change is unsupported or produces unusable geometry.
    """
    features = step_analyzer.analyze(step_path)
    cylinders = {c["id"]: c for c in features["cylinders"]}
    planes = {p["id"]: p for p in features["planes"]}
    model = cq.importers.importStep(step_path)

    cylinder_commands = []
    moves = {}
    for update in updates:
        face_id = update.get("id")
        if update.get("type") == "cylinder" and face_id in cylinders:
            command = {"action": "resize_hole", "face_id": face_id}
            if "radius_mm" in update:
                command["new_radius"] = float(update["radius_mm"])
            if "location" in update:
                command["new_location"] = [float(v) for v in update["location"]]
            cylinder_commands.append(command)
        elif update.get("type") == "plane" and face_id in planes:
            for normal, offset, distance, anchor in _plane_movements(model, face_id, update, planes[face_id]):
                key = (tuple(round(v, 4) for v in normal), round(offset, 3))
                if key in moves and abs(moves[key][2] - distance) > _TOL:
                    raise ValueError("Two changes move the same face by different amounts.")
                moves[key] = (normal, offset, distance, anchor)
        else:
            raise ValueError(f"Editing {update.get('type')} face {face_id} is not supported.")

    if not cylinder_commands and not moves:
        raise ValueError("No supported changes to apply.")

    current = step_path
    intermediates = []

    def run(commands, source_features):
        nonlocal current
        result = execute_action(current, commands, source_features)
        if current != step_path:
            intermediates.append(current)
        current = result["step_file"]

    try:
        if cylinder_commands:
            run(cylinder_commands, features)

        for normal, offset, distance, anchor in moves.values():
            matches = _find_faces(_plane_faces(cq.importers.importStep(current)), normal, offset)
            # A location edit moves one face; a size edit moves every face on that side.
            remaining = 1 if anchor else len(matches)
            while remaining:
                matches = _find_faces(_plane_faces(cq.importers.importStep(current)), normal, offset)
                if not matches:
                    break
                if anchor:
                    index, _ = min(matches, key=lambda m: (m[1].Center() - cq.Vector(*anchor)).Length)
                else:
                    index = matches[0][0]
                run([{"action": "extrude_face", "face_id": f"f{index}", "distance": distance}], features)
                remaining -= 1
    except Exception:
        if current != step_path:
            intermediates.append(current)
        raise
    finally:
        for path in intermediates:
            try:
                os.remove(path)
            except OSError:
                pass

    return current
