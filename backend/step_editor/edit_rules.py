"""Deterministic interpretation of common STEP edit prompts.

Simple, unambiguous requests ("make the hole 8 mm diameter", "remove the
hole", "make the plate 5 mm thicker", "add a 6 mm hole at (10, 10)") are
turned into edit actions here, without an LLM call. Anything this module
does not understand exactly returns None and is passed to the LLM instead.
"""
import re
from typing import Dict, List, Optional

NUM = r"(-?\d+(?:\.\d+)?)"
_CONTEXT_BLOCK = re.compile(r"^\[(?:Face Groups|Named Points)[^\]]*\]\n(?:[ \t]*•.*\n)*\s*")

_HOLE_WORDS = r"\b(?:holes?|bores?|openings?)\b"
_BOSS_WORDS = r"\b(?:boss(?:es)?|pins?|pegs?|posts?|shafts?|studs?|cylinders?)\b"
_REMOVE = r"\b(?:remove|delete|fill(?:\s+in)?|get rid of|eliminate|close)\b"
_MOVE = r"\b(?:move|shift|relocate|reposition|translate)\b"
_ADD = r"\b(?:add|drill|create|cut|put|place|insert|make a|make an|new)\b"
_INCREASE = r"\b(?:increase|enlarge|expand|grow|widen|bigger|larger)\b"
_DECREASE = r"\b(?:decrease|reduce|shrink|narrow|smaller)\b"
_DIAMETER = r"(?:\bdiameter\b|\bdia\b|ø)"
_RADIUS = r"\bradius\b"
_FILLET = r"\b(?:fillet(?:s|ed)?|round(?:ed)?\s+(?:off\s+)?(?:(?:the|all|every)\s+)*(?:\w+\s+)?(?:edges?|corners?))\b"
_CHAMFER = r"\b(?:chamfer(?:s|ed)?|bevel(?:s|led|ed)?)\b"


def strip_context(prompt: str) -> str:
    """Remove the face-group / named-point blocks the UI prepends."""
    text = prompt.strip()
    while True:
        stripped = _CONTEXT_BLOCK.sub("", text, count=1)
        if stripped == text:
            return text
        text = stripped.strip()


# ─── Feature grouping ──────────────────────────────────────────────────────────

def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _axis_point(cyl: dict) -> List[float]:
    """A point on the cylinder axis level with the face centre."""
    loc, axis = cyl["location"], cyl["axis"]
    centre = cyl.get("center", loc)
    t = _dot(_sub(centre, loc), axis)
    return [l + a * t for l, a in zip(loc, axis)]


def feature_groups(features: dict) -> List[dict]:
    """Merge cylinder faces that form one hole or boss (split faces share an axis)."""
    groups: List[dict] = []
    for cyl in features.get("cylinders", []):
        point = _axis_point(cyl)
        for g in groups:
            if g["is_hole"] != cyl["is_hole"] or abs(g["radius"] - cyl["radius_mm"]) > 1e-3:
                continue
            if abs(abs(_dot(g["axis"], cyl["axis"])) - 1) > 1e-4:
                continue
            offset = _sub(point, g["center"])
            along = _dot(offset, g["axis"])
            if sum((o - along * a) ** 2 for o, a in zip(offset, g["axis"])) ** 0.5 > 1e-3:
                continue
            g["faces"].append(cyl["id"])
            g["arc"] += cyl.get("arc_deg", 360.0)
            break
        else:
            groups.append({
                "id": cyl["id"],
                "faces": [cyl["id"]],
                "radius": cyl["radius_mm"],
                "is_hole": cyl["is_hole"],
                "axis": cyl["axis"],
                "center": point,
                "arc": cyl.get("arc_deg", 360.0),
            })
    # Partial cylinders (fillets, rounded edges) are not holes or bosses.
    return [g for g in groups if g["arc"] >= 270]


def describe_groups(groups: List[dict]) -> List[dict]:
    """Compact hole/boss list for the LLM context."""
    return [{
        "face_id": g["id"],
        "all_face_ids": g["faces"],
        "kind": "hole" if g["is_hole"] else "boss/shaft",
        "diameter_mm": round(g["radius"] * 2, 4),
        "radius_mm": g["radius"],
        "axis_point": [round(v, 4) for v in g["center"]],
        "axis": g["axis"],
    } for g in groups]


# ─── Helpers ───────────────────────────────────────────────────────────────────

def _face_ids(text: str) -> List[str]:
    return sorted({m.lower() for m in re.findall(r"\bf\d+\b", text, re.I)})


def _targets(text: str, groups: List[dict], kind: Optional[bool]) -> Optional[List[dict]]:
    """Pick the hole(s)/boss(es) the prompt refers to, or None if unclear."""
    ids = _face_ids(text)
    if ids:
        found = []
        for fid in ids:
            match = next((g for g in groups if fid in g["faces"]), None)
            if match is None:
                return None
            if match not in found:
                found.append(match)
        return found
    if kind is None:
        return None
    candidates = [g for g in groups if g["is_hole"] == kind]
    if not candidates:
        return None
    plural = bool(re.search(r"\b(?:holes|bores|openings|bosses|pins|pegs|posts|shafts|studs|cylinders)\b", text))
    if re.search(r"\b(?:all|every|each|both)\b", text):
        return candidates
    if re.search(r"\b(?:largest|biggest)\b", text):
        top = max(g["radius"] for g in candidates)
        picked = [g for g in candidates if abs(g["radius"] - top) < 1e-3]
        return picked if len(picked) == 1 or plural else None
    if re.search(r"\bsmallest\b", text):
        low = min(g["radius"] for g in candidates)
        picked = [g for g in candidates if abs(g["radius"] - low) < 1e-3]
        return picked if len(picked) == 1 or plural else None
    return candidates if len(candidates) == 1 else None


def _kind(text: str) -> Optional[bool]:
    hole = bool(re.search(_HOLE_WORDS, text))
    boss = bool(re.search(_BOSS_WORDS, text))
    if hole == boss:
        return None
    return hole


def _point(text: str, prefix: str) -> Optional[List[float]]:
    """Read '<prefix> [x, y, z]', '(x, y)' or 'x=.. y=..' coordinates."""
    m = re.search(prefix + r"\s*[\[(]\s*" + NUM + r"\s*,\s*" + NUM + r"(?:\s*,\s*" + NUM + r")?\s*[\])]", text)
    if m:
        return [float(v) for v in m.groups() if v is not None]
    m = re.search(prefix + r"\s*x\s*=\s*" + NUM + r"\s*,?\s*(?:and\s+)?y\s*=\s*" + NUM
                  + r"(?:\s*,?\s*(?:and\s+)?z\s*=\s*" + NUM + r")?", text)
    if m:
        return [float(v) for v in m.groups() if v is not None]
    return None


def _wants_centre(text: str) -> bool:
    return bool(re.search(r"\b(?:to|at|in)\s+the\s+(?:middle|cent(?:er|re))\b", text))


def _size(text: str) -> Optional[tuple]:
    """('diameter'|'radius', value) for an absolute size, or None."""
    patterns = [
        ("diameter", _DIAMETER + r"\s*(?:to|of|=|:|is|should be|becomes?|at)?\s*" + NUM),
        ("diameter", NUM + r"\s*(?:mm)?\s*" + _DIAMETER),
        ("radius", _RADIUS + r"\s*(?:to|of|=|:|is|should be|becomes?|at)?\s*" + NUM),
        ("radius", NUM + r"\s*(?:mm)?\s*" + _RADIUS),
    ]
    not_length = r"(?![\d.])(?!\s*(?:mm)?\s*(?:tall|high|long|deep|thick)\b)"
    found = set()
    for name, pattern in patterns:
        for m in re.finditer(pattern + not_length, text):
            found.add((name, float(m.group(1))))
    return found.pop() if len(found) == 1 else None


def _relative(text: str) -> Optional[float]:
    """Signed 'by N mm' change, or None."""
    m = re.search(r"\bby\s+" + NUM + r"\s*(?:mm)?(?!\s*%)\b", text)
    if not m or "%" in text:
        return None
    up, down = re.search(_INCREASE, text), re.search(_DECREASE, text)
    if bool(up) == bool(down):
        return None
    return float(m.group(1)) * (1 if up else -1)


# ─── Individual rules ──────────────────────────────────────────────────────────

def _rule_remove(text, groups, features):
    if not re.search(_REMOVE, text) or re.search(_MOVE + "|" + _ADD, text):
        return None
    targets = _targets(text, groups, _kind(text))
    if not targets:
        return None
    return [{"action": "defeature", "face_id": g["id"], "face_ids": g["faces"]} for g in targets]


def _rule_resize(text, groups, features):
    if re.search(_MOVE + "|" + _ADD + "|" + _REMOVE, text) or _point(text, r"\bat"):
        return None
    targets = _targets(text, groups, _kind(text))
    if not targets:
        return None

    size = _size(text)
    change = _relative(text)
    if size and change is None:
        name, value = size
        if value <= 0:
            return None
        new_r = value / 2 if name == "diameter" else value
        return [{"action": "resize_hole", "face_id": g["id"], "new_radius": new_r} for g in targets]

    if change is not None and not size:
        if re.search(_DIAMETER, text):
            delta_r = change / 2
        elif re.search(_RADIUS, text):
            delta_r = change
        else:
            return None   # "make it bigger by 2" is ambiguous: radius or diameter?
        return [{"action": "resize_hole", "face_id": g["id"], "new_radius": g["radius"] + delta_r}
                for g in targets]

    # "make the hole 20% bigger", "double the hole size", "halve the hole"
    factor = None
    pct = re.search(NUM + r"\s*%", text)
    if pct and not size:
        up, down = re.search(_INCREASE, text), re.search(_DECREASE, text)
        if bool(up) != bool(down):
            factor = 1 + float(pct.group(1)) / 100 * (1 if up else -1)
    elif not size and change is None and not re.search(r"\b(?:width|length|height|thickness|plate|part|edge|of the)\b", text):
        own_size = r"(?:the\s+)?(?:size|diameter|radius|holes?|bosses|boss|pins?)\b"
        if re.search(r"\bdouble\s+" + own_size + r"|\btwice\s+as\s+(?:big|large|wide)\b", text):
            factor = 2.0
        elif re.search(r"\bhalve\s+" + own_size + r"|\bhalf\s+(?:the\s+)?(?:size|diameter)\b", text):
            factor = 0.5
    if factor is not None:
        if factor <= 0:
            return None
        return [{"action": "resize_hole", "face_id": g["id"], "new_radius": g["radius"] * factor}
                for g in targets]

    # "resize the hole to 8 mm", "make the hole 8mm" → hole sizes are given as diameters.
    m = (re.search(r"\b(?:make|change|set|resize)\b.*\bto\s+" + NUM + r"\s*mm\b", text)
         or re.search(r"\b(?:make|change|set|resize)\s+(?:the\s+|this\s+|that\s+)?(?:holes?|bores?)\s+"
                      + NUM + r"\s*mm\b(?!\s*(?:deep|long|tall|high|wider|narrower|smaller|bigger|larger|"
                      r"in|from|to|away|left|right|up|down))", text))
    if m and not size and change is None and _kind(text) is not None:
        return [{"action": "resize_hole", "face_id": g["id"], "new_radius": float(m.group(1)) / 2}
                for g in targets]
    return None


def _rule_move(text, groups, features):
    if not re.search(_MOVE, text) or re.search(_ADD + "|" + _REMOVE, text):
        return None
    targets = _targets(text, groups, _kind(text))
    if not targets:
        return None

    bbox = features.get("bounding_box", {})
    destination = _point(text, r"\bto")
    if destination is None and _wants_centre(text) and bbox.get("center"):
        destination = list(bbox["center"])
    if destination is not None:
        if len(targets) != 1:
            return None
        g = targets[0]
        if len(destination) == 2:
            destination = destination + [g["center"][2]]
        return [{"action": "reposition", "face_id": g["id"], "new_location": destination}]

    m = (re.search(r"\bby\s+" + NUM + r"\s*(?:mm)?\s*(?:in|along|on)?\s*(?:the\s+)?([+-]?)\s*([xyz])\b", text)
         or re.search(NUM + r"\s*mm\s+(?:in|along|on)\s+(?:the\s+)?([+-]?)\s*([xyz])\b", text))
    if not m:
        return None
    amount = float(m.group(1)) * (-1 if m.group(2) == "-" else 1)
    axis = "xyz".index(m.group(3))
    moves = []
    for g in targets:
        loc = list(g["center"])
        loc[axis] += amount
        moves.append({"action": "reposition", "face_id": g["id"], "new_location": loc})
    return moves


_SIDE_WORDS = [
    ("top", 2, r"\b(?:thick|thicker|thinner|thickness|tall|taller|height|higher)\b"),
    ("right", 0, r"\b(?:long|longer|length)\b"),
    ("back", 1, r"\b(?:wide|wider|narrower|width)\b"),
]


def _main_face(features, side, axis):
    """The largest planar face on the given side, if it covers most of the part."""
    bbox = features.get("bounding_box", {})
    planes = [p for p in features.get("planes", []) if p.get("side") == side]
    if not planes or not bbox:
        return None
    face = max(planes, key=lambda p: p["area_mm2"])
    dims = [bbox["x_mm"], bbox["y_mm"], bbox["z_mm"]]
    footprint = 1.0
    for k in range(3):
        if k != axis:
            footprint *= dims[k]
    return face if footprint > 0 and face["area_mm2"] >= 0.5 * footprint else None


def _rule_extrude(text, groups, features):
    if re.search(_MOVE + "|" + _ADD + "|" + _REMOVE, text) or _kind(text) is not None:
        return None
    bbox = features.get("bounding_box", {})
    if not bbox:
        return None

    # Explicit planar face: "extrude f2 by 5 mm", "push f4 in by 2 mm"
    ids = _face_ids(text)
    planes = {p["id"]: p for p in features.get("planes", [])}
    if ids:
        if len(ids) != 1 or ids[0] not in planes:
            return None
        m = re.search(r"\bby\s+" + NUM + r"\s*(?:mm)?\b", text)
        if not m or not re.search(r"\b(?:extrude|pull|push|offset|grow|shrink|thicken|thin)\b", text):
            return None
        distance = float(m.group(1))
        if re.search(r"\b(?:in|inwards?|into|cut|shrink|thin|reduce|decrease)\b", text):
            distance = -abs(distance)
        return [{"action": "extrude_face", "face_id": ids[0], "distance": distance}]

    matches = [(side, axis) for side, axis, words in _SIDE_WORDS if re.search(words, text)]
    if re.search(r"\bshorter\b", text):
        matches.append(("right", 0) if re.search(r"\blength\b", text) else ("top", 2))
    matches = list(dict.fromkeys(matches))
    if len(matches) != 1:
        return None
    side, axis = matches[0]
    face = _main_face(features, side, axis)
    if face is None:
        return None
    extent = [bbox["x_mm"], bbox["y_mm"], bbox["z_mm"]][axis]

    m = re.search(NUM + r"\s*mm\s+(thicker|thinner|taller|shorter|longer|wider|narrower|higher)\b", text)
    if m:
        grow = m.group(2) in ("thicker", "taller", "longer", "wider", "higher")
        distance = float(m.group(1)) * (1 if grow else -1)
    else:
        change = _relative(text)
        absolute = (re.search(r"\b(?:thickness|height|length|width)\s*(?:to|of|=|:|is|should be)?\s*" + NUM, text)
                    or re.search(NUM + r"\s*mm\s+(?:thick|tall|high|long|wide)\b", text))
        if change is not None and not absolute:
            distance = change
        elif absolute and change is None and re.search(r"\b(?:make|change|set|increase|reduce|decrease)\b", text):
            distance = float(absolute.group(1)) - extent
        else:
            return None
    if abs(distance) < 1e-9 or -distance >= extent:
        return None
    return [{"action": "extrude_face", "face_id": face["id"], "distance": distance}]


def _rule_add(text, groups, features):
    if not re.search(_ADD, text) or re.search(_MOVE + "|" + _REMOVE, text):
        return None
    kind = _kind(text)
    if kind is None or _face_ids(text):
        return None
    bbox = features.get("bounding_box", {})
    if not bbox:
        return None

    size = _size(text)
    if size is None:
        m = re.search(NUM + r"\s*mm\s+(?:through[- ])?(?:holes?|boss|pin|peg|post|stud|cylinder)\b", text)
        if not m:
            return None
        size = ("diameter", float(m.group(1)))
    radius = size[1] / 2 if size[0] == "diameter" else size[1]
    if radius <= 0:
        return None

    location = _point(text, r"\bat")
    if location is None and _wants_centre(text):
        location = list(bbox["center"][:2])
    if location is None:
        return None
    x, y = location[0], location[1]
    zmin, zmax = bbox["min"][2], bbox["max"][2]

    if kind:   # hole, drilled downwards from the top
        depth = re.search(NUM + r"\s*mm\s+deep\b|\bdepth\s*(?:of|=|:)?\s*" + NUM, text)
        if depth:
            d = float(depth.group(1) or depth.group(2))
            return [{"action": "create_cylinder", "location": [x, y, zmax + 1.0], "axis": [0, 0, -1],
                     "radius": radius, "height": d + 1.0, "is_hole": True}]
        return [{"action": "create_cylinder", "location": [x, y, zmax + 1.0], "axis": [0, 0, -1],
                 "radius": radius, "height": (zmax - zmin) + 2.0, "is_hole": True}]

    tall = re.search(NUM + r"\s*mm\s+(?:tall|high|long)\b|\b(?:height|length)\s*(?:of|=|:)?\s*" + NUM, text)
    if not tall:
        return None
    h = float(tall.group(1) or tall.group(2))
    if h <= 0:
        return None
    z = location[2] if len(location) == 3 else zmax
    return [{"action": "create_cylinder", "location": [x, y, z - 0.01], "axis": [0, 0, 1],
             "radius": radius, "height": h + 0.01, "display_height": h, "is_hole": False}]


def _rule_edges(text, groups, features):
    """"fillet the edges by 2 mm", "chamfer the top edges 1 mm", "round the corners by 5 mm"."""
    if re.search(_MOVE + "|" + _REMOVE, text):
        return None
    sizes = re.findall(NUM + r"\s*mm\b", text) or re.findall(r"\b(?:by|of|radius|to)\s+" + NUM, text)
    if len(sizes) != 1 or float(sizes[0]) <= 0:
        return None
    action = {"action": "chamfer_edges" if re.search(_CHAMFER, text) else "fillet_edges",
              "size": float(sizes[0])}

    if _face_ids(text) or _kind(text) is not None:
        ids = _face_ids(text)
        if len(ids) == 1:
            return [{**action, "edges": "face", "face_id": ids[0]}]
        targets = _targets(text, groups, _kind(text))
        if not targets:
            return None
        return [{**action, "edges": "face", "face_id": g["id"]} for g in targets]

    scopes = [scope for scope, words in (
        ("top", r"\b(?:top|upper)\b"), ("bottom", r"\b(?:bottom|lower)\b"),
        ("vertical", r"\b(?:vertical|corners?|side)\b")) if re.search(words, text)]
    if len(scopes) > 1:
        return None
    if not scopes and re.search(r"\b(?:left|right|front|back|inner|inside|outer|outside)\b", text):
        return None
    return [{**action, "edges": scopes[0] if scopes else "all"}]


_RULES = (_rule_remove, _rule_move, _rule_add, _rule_resize, _rule_extrude)

_VERBS = (r"(?:make|move|remove|add|drill|change|set|increase|decrease|reduce|enlarge|shift|"
          r"delete|fill|cut|extrude|push|pull|resize|put|place|insert|create|shrink|widen|"
          r"thicken|shorten|lengthen|relocate|reposition|fillet|round|chamfer|bevel)")
# "make it thinner and remove the hole": several edits at once go to the LLM.
_COMPOUND = re.compile(r"(?:\b(?:and|then|also|plus)\b|[,;])\s*(?:then\s+|also\s+)?" + _VERBS + r"\b")


def interpret(prompt: str, features: dict) -> Optional[List[Dict]]:
    """Return edit actions for a clear, simple prompt, or None to ask the LLM."""
    text = strip_context(prompt).lower().replace("×", "x")
    text = re.sub(r"\s+", " ", text)
    if not text or _COMPOUND.search(text):
        return None
    groups = feature_groups(features)
    results = []
    # "Add a 2 mm fillet" must not be read as adding or resizing a hole.
    rules = (_rule_edges,) if re.search(_FILLET + "|" + _CHAMFER, text) else _RULES
    for rule in rules:
        try:
            actions = rule(text, groups, features)
        except (KeyError, IndexError, TypeError, ValueError):
            actions = None
        if actions:
            results.append(actions)
    # Exactly one rule must claim the prompt; anything else goes to the LLM.
    return results[0] if len(results) == 1 else None
