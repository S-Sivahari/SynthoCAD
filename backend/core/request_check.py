"""Compare a finished model with what the user asked for.

A valid solid is not necessarily the right solid. These checks need no AI:

* every length in the prompt should be measurable somewhere on the model;
* the holes should match in number, go through, and sit the stated distance from an edge;
* every cut must remove material and every join must add some;
* the result should be one connected piece.

Problems are fed back to the LLM for another try, and shown to the user as
warnings if they remain.
"""
import re
from typing import Any, Dict, List, NamedTuple, Optional, Sequence, Tuple

import cadquery as cq
import numpy as np
from OCP.BRepAdaptor import BRepAdaptor_Surface

_UNITS = {
    "mm": 1.0, "millimeter": 1.0, "millimetre": 1.0, "cm": 10.0, "centimeter": 10.0,
    "centimetre": 10.0, "m": 1000.0, "meter": 1000.0, "metre": 1000.0,
    "inch": 25.4, "inche": 25.4, "in": 25.4, '"': 25.4,
}
_UNIT = r'(?:millimet(?:er|re)s?|centimet(?:er|re)s?|met(?:er|re)s?|inch(?:es)?|mm|cm|m|in|")'
_NUMBER = r"\d+(?:\.\d+)?"
# "60 x 40 x 10 mm": the last unit applies to the whole chain.
_LENGTH = re.compile(
    rf'(?<![\w.±+/-])(?P<chain>{_NUMBER}(?:\s*{_UNIT})?(?:\s*(?:x|×|by|\*)\s*{_NUMBER}(?:\s*{_UNIT})?)*)'
    r"(?![\w.²³^])", re.I)
# Lengths that describe something other than a feature size.
_NOT_A_SIZE = re.compile(r"\s*(?:module|pitch|tolerance|clearance|accuracy|resolution)\b", re.I)
_TOLERANCE_BEFORE = re.compile(r"(?:±|\+/-|tolerance(?: of)?|module(?: of)?|pitch(?: of)?)\s*$", re.I)

# Beyond this many distinct values, pairwise distances stop being informative.
_MAX_VALUES = 600


def requested_lengths(prompt: str) -> List[float]:
    """Lengths in millimetres that the prompt states with a unit."""
    lengths: List[float] = []
    for match in _LENGTH.finditer(prompt):
        if _NOT_A_SIZE.match(prompt, match.end()) or _TOLERANCE_BEFORE.search(prompt[:match.start()]):
            continue
        items = re.findall(rf"({_NUMBER})\s*({_UNIT})?", match.group("chain"), re.I)
        units = [unit for _, unit in items if unit]
        if not units:
            continue
        for number, unit in items:
            key = (unit or units[-1]).lower()
            value = float(number) * (_UNITS.get(key) or _UNITS[key.rstrip("s")])
            if value > 0 and value not in lengths:
                lengths.append(value)
    return lengths


def _differences(values: Sequence[float]) -> np.ndarray:
    unique = np.unique(np.round(np.asarray(list(values), dtype=float), 4))
    if len(unique) > _MAX_VALUES:
        return np.empty(0)
    return np.abs(unique[:, None] - unique[None, :]).ravel()


def measured_lengths(step_path: str) -> np.ndarray:
    """Every size that can be read off the model: extents, edges, radii, spacings."""
    shape = cq.Compound.makeCompound(cq.importers.importStep(str(step_path)).solids().vals())
    box = shape.BoundingBox()
    coordinates = [[box.xmin, box.xmax], [box.ymin, box.ymax], [box.zmin, box.zmax]]
    radii, centres, singles = {0.0}, set(), []

    for vertex in shape.Vertices():
        for axis, value in enumerate(vertex.toTuple()):
            coordinates[axis].append(value)
    for edge in shape.Edges():
        if edge.geomType() == "LINE":
            singles.append(edge.Length())
        elif edge.geomType() == "CIRCLE":
            radii.add(round(edge.radius(), 4))
            centre = edge.arcCenter().toTuple()
            centres.add(tuple(round(v, 3) for v in centre))
            for axis, value in enumerate(centre):
                coordinates[axis].append(value)
    for face in shape.Faces():
        kind = face.geomType()
        if kind == "SPHERE":
            radii.add(round(face._geomAdaptor().Sphere().Radius(), 4))
        elif kind == "TORUS":
            radii.add(round(face._geomAdaptor().Torus().MinorRadius(), 4))

    # Radii, diameters and wall thicknesses.
    thicknesses = _differences(sorted(radii))
    parts = [np.asarray(singles), thicknesses, 2 * np.asarray(sorted(radii))]
    parts += [_differences(axis) for axis in coordinates]
    if 1 < len(centres) <= _MAX_VALUES:
        points = np.asarray(sorted(centres))
        spacing = np.linalg.norm(points[:, None] - points[None, :], axis=2).ravel()
        parts += [spacing, 2 * spacing]  # hole spacing, and bolt-circle diameters
    return np.unique(np.round(np.concatenate(parts), 4))


def missing_lengths(prompt: str, step_path: str) -> List[float]:
    """Lengths stated in *prompt* that the model does not show anywhere."""
    wanted = requested_lengths(prompt)
    if not wanted:
        return []
    measured = measured_lengths(step_path)
    return [
        value for value in wanted
        if not measured.size or np.abs(measured - value).min() > max(0.02, value * 0.002)
    ]


_COUNTS = {word: n for n, word in enumerate(
    "one two three four five six seven eight nine ten eleven twelve".split(), 1)}
_COUNTS.update({"pair": 2, "single": 1})
# "four 8 mm holes", "6 x M5 clearance holes", "two 6 mm diameter mounting holes"
_HOLES = re.compile(
    rf"\b(?P<count>\d{{1,3}}|{'|'.join(_COUNTS)})\b(?!\s*(?:mm|cm|m|inch|in)\b)(?!\.\d)"
    rf"(?P<between>(?:[\s,-]+(?!and\b|with\b|by\b|holes?\b)[\w.]+){{0,6}}?)[\s-]+holes\b", re.I)


def requested_holes(prompt: str) -> List[tuple]:
    """(count, diameter or None) for every group of holes whose number is stated."""
    found = []
    for match in _HOLES.finditer(prompt):
        word = match.group("count").lower()
        sizes = requested_lengths(match.group("between"))
        radius = re.search(r"\bradius\b", match.group("between"), re.I)
        diameter = sizes[0] * (2 if radius else 1) if len(sizes) == 1 else None
        found.append((_COUNTS.get(word) or int(word), diameter))
    return found


class Hole(NamedTuple):
    diameter: float
    ends: Tuple[cq.Vector, cq.Vector]  # where the axis enters and leaves
    through: bool                      # open at both ends
    complete: bool                     # a full circle, not a notch in the surface


def measured_holes(step_path: str) -> List[Hole]:
    """Every round hole in the model: inward-facing cylinders of about half a turn or more."""
    model = cq.importers.importStep(str(step_path))
    solids = model.solids().vals()
    sweeps: Dict[tuple, float] = {}
    for face in model.faces("%CYLINDER").vals():
        surface = BRepAdaptor_Surface(face.wrapped)
        cylinder = surface.Cylinder()
        low, high = surface.FirstVParameter(), surface.LastVParameter()
        axis = cq.Vector(cylinder.Axis().Direction())
        origin = cq.Vector(cylinder.Location())
        point = cq.Vector(surface.Value(
            (surface.FirstUParameter() + surface.LastUParameter()) / 2, (low + high) / 2))
        if (point - origin - axis * (point - origin).dot(axis)).dot(face.normalAt(point)) > 0:
            continue  # faces outward: a boss or shaft
        # A hole may be split into several faces; they share the same end points.
        ends = sorted(tuple(round(c, 2) + 0.0 for c in (origin + axis * v).toTuple()) for v in (low, high))
        key = (round(cylinder.Radius(), 3), *ends)
        sweeps[key] = sweeps.get(key, 0.0) + surface.LastUParameter() - surface.FirstUParameter()

    holes = []
    for (radius, start, end), sweep in sweeps.items():
        if sweep < 2.5:
            continue  # a rounded inside corner
        start, end = cq.Vector(*start), cq.Vector(*end)
        step = (end - start).normalized() * 0.05
        blocked = any(solid.isInside(tip) for solid in solids for tip in (start - step, end + step))
        holes.append(Hole(2 * radius, (start, end), not blocked, sweep > 6.2))
    return holes


# "10 mm from each edge", "12 mm from the two nearest edges"
_FROM_EDGE = re.compile(rf"({_NUMBER}\s*{_UNIT})\s+(?:away\s+)?(?:in\s+)?from\s+(?:[a-z]+\s+){{0,3}}?(?:edges?|sides?)\b", re.I)
_NOT_THROUGH = re.compile(r"\b(deep|depth|blind|tapped|threaded|counterbor\w*|countersink|countersunk|pocket|recess\w*)\b", re.I)


_HOLE_SIZE = re.compile(rf"({_NUMBER}\s*{_UNIT})[\s-]+(?:diameter\s+)?(?:\w+\s+)?(?:holes?|bores?)\b", re.I)


def hole_problems(prompt: str, step_path: str) -> List[str]:
    """Wrong number of holes, holes that stop half way, or wrong distance from the edge."""
    wanted = requested_holes(prompt)
    from_edge = requested_lengths(" ".join(_FROM_EDGE.findall(prompt)))
    sizes = requested_lengths(", ".join(_HOLE_SIZE.findall(prompt)))
    if not (wanted or from_edge or sizes):
        return []
    found = measured_holes(step_path)
    holes = [h for h in found if h.complete]
    problems = [
        f"A {_fmt(size)} mm hole breaks out through the side of the part; its centre is at or near a surface."
        for size in sizes if any(not h.complete and abs(h.diameter - size) <= 0.05 for h in found)
    ]
    for count, diameter in wanted:
        matching = [h for h in holes if diameter is None or abs(h.diameter - diameter) <= 0.05]
        size = f" {_fmt(diameter)} mm" if diameter else ""
        if len(matching) < count:
            problems.append(f"{count}{size} holes were requested, but the model has {len(matching)}.")
        elif not _NOT_THROUGH.search(prompt) and sum(h.through for h in matching) < count:
            problems.append(f"The{size} holes do not go all the way through.")

    if from_edge and holes:
        box = cq.importers.importStep(str(step_path)).combine().val().BoundingBox()
        sides = ((box.xmin, box.xmax), (box.ymin, box.ymax), (box.zmin, box.zmax))
        distances = [
            (abs(position - side), hole.diameter / 2)
            for hole in holes for position, pair in zip(hole.ends[0].toTuple(), sides) for side in pair
        ]
        for value in from_edge:
            # "From the edge" may mean the hole's centre or its rim.
            if not any(min(abs(d - value), abs(d - radius - value)) <= 0.05 for d, radius in distances):
                problems.append(f"No hole is {_fmt(value)} mm from an edge, as requested.")
    return problems


def _fmt(value: float) -> str:
    return f"{value:.3f}".rstrip("0").rstrip(".")


def find_problems(prompt: str, step_path: str, geometry: Dict[str, Any],
                  ineffective: Optional[List[str]] = None) -> List[str]:
    """Plain-language list of ways the model differs from the request."""
    problems = list(ineffective or [])
    missing = missing_lengths(prompt, step_path)
    if missing:
        size = " × ".join(_fmt(v) for v in geometry["bbox_mm"])
        problems.append(
            f"Requested but not found in the model: {', '.join(_fmt(v) + ' mm' for v in missing)}. "
            f"The overall size is {size} mm (X × Y × Z)."
        )
    problems += hole_problems(prompt, step_path)
    if geometry["solids"] > 1 and not re.search(r"\b(assembly|separate|pieces|set of|pair of)\b", prompt, re.I):
        problems.append(
            f"The model consists of {geometry['solids']} separate solids; "
            "some features are not connected."
        )
    return problems
