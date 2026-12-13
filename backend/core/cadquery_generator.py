import json
import math
from pathlib import Path
from typing import Optional

from utils.security import safe_name


def _num(value) -> float:
    """Coerce a JSON value to a finite number before it is written into code."""
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"Non-finite number in CAD JSON: {value!r}")
    return number


def _vec(values, size):
    if len(values) < size:
        raise ValueError(f"Expected {size} numbers, got {values!r}")
    return [_num(v) for v in values[:size]]


def _comment(text) -> str:
    """Keep free text on a single comment line."""
    return "".join(c if c.isprintable() else " " for c in str(text))[:200]


def _in_sketch_plane(vector):
    """Convert a revolve axis or origin to the 2D frame of the XZ sketch plane.

    Revolve profiles are drawn as [X, Z] points, but CadQuery reads the axis in
    local sketch coordinates, whose third component is the plane normal. A
    global Z axis such as [0, 0, 1] therefore has to become local [0, 1, 0],
    otherwise the profile spins around its own normal and has no volume. The
    value may be given along Z or along local Y; both mean "up the sketch".
    """
    x, y, z = _vec(vector, 3)
    return [x, z if abs(z) > 1e-9 else y, 0.0]


def _follow_outline(items: list) -> list:
    """Order lines and arcs so each one starts where the previous one ended.

    Edges may be numbered per kind (line_1, line_2, arc_1, line_3), so the numbers
    alone do not give the drawing order. If the edges do not form one connected
    chain, the numbered order is returned unchanged.
    """
    if len(items) < 2 or any(kind == "circle" for _, kind, _ in items):
        return items

    def meets(a, b):
        return math.dist(_vec(a, 2), _vec(b, 2)) < 1e-4

    chain, remaining = [items[0]], items[1:]
    while remaining:
        end = chain[-1][2]["End Point"]
        following = next((i for i in remaining if meets(i[2]["Start Point"], end)), None)
        if following:
            chain.append(following)
        else:
            following = next((i for i in remaining if meets(i[2]["End Point"], end)), None)
            if not following:
                return items
            number, kind, edge = following
            chain.append((number, kind, {
                **edge, "Start Point": edge["End Point"], "End Point": edge["Start Point"],
            }))
        remaining.remove(following)
    return chain


class CadQueryGenerator:
    def __init__(self, json_data, output_name: Optional[str] = None):
        if isinstance(json_data, str):
            self.data = json.loads(json_data)
        else:
            self.data = json_data
        self.output_name = output_name
        self.code_lines = []
        self.indent = 0

    def add_line(self, line):
        self.code_lines.append("    " * self.indent + line)

    def generate(self):
        self.code_lines = []
        self.add_line("import cadquery as cq")
        self.add_line("import math")
        self.add_line("")

        parts = self.data.get("parts", {})
        sorted_parts = sorted(parts.items(), key=lambda x: int(x[0].split("_")[1]))

        result_var = "result"

        for part_name, part_data in sorted_parts:
            part_num = str(int(part_name.split("_")[1]))
            desc_name = part_data.get("description", {}).get("name", "Feature")
            self.add_line(f"# --- part_{part_num}: {_comment(desc_name)} ---")
            self.generate_part(part_data, part_num, result_var)
            self.add_line("")

        file_stem = safe_name(self.output_name or self.data.get("final_name"))
        self.add_line(f"cq.exporters.export({result_var}, '{file_stem}.step')")

        return "\n".join(self.code_lines)

    def generate_part(self, part, part_num, result_var):
        coord_sys = part.get("coordinate_system", {})
        euler = _vec(coord_sys.get("Euler Angles", [0, 0, 0]), 3)
        trans = _vec(coord_sys.get("Translation Vector", [0, 0, 0]), 3)

        has_sketch = "sketch" in part
        has_revolve = "revolve_profile" in part
        has_hole = "hole_feature" in part

        if has_sketch:
            self.generate_sketch_extrusion(part, part_num, result_var, euler, trans)
        elif has_revolve:
            self.generate_revolve(part, part_num, result_var, euler, trans)
        elif has_hole:
            self.generate_hole_feature(part, part_num, result_var, euler, trans)

        if "mirror" in part:
            self.generate_mirror(part["mirror"], result_var)

        if "post_processing" in part:
            for proc in part["post_processing"]:
                if "radius" in proc:
                    self.generate_edge_treatment("fillet", proc["radius"], proc, result_var)
                elif "distance" in proc:
                    self.generate_edge_treatment("chamfer", proc["distance"], proc, result_var)

    def generate_profile(self, loop_data, scale):
        """Draw one sketch loop on the current workplane."""
        for key, polygon in loop_data.items():
            if key.startswith("polygon_"):
                self.generate_polygon(polygon, scale)
                return

        items = []
        for key in loop_data:
            for kind in ("line", "arc", "circle"):
                if key.startswith(f"{kind}_"):
                    items.append((int(key.split("_")[1]), kind, loop_data[key]))
        items.sort(key=lambda x: x[0])
        items = _follow_outline(items)

        def point(values):
            x, y = _vec(values, 2)
            return x * scale, y * scale

        position = None
        for idx, (_, item_type, item_data) in enumerate(items):
            if item_type == "circle":
                cx, cy = point(item_data["Center"])
                radius = _num(item_data["Radius"]) * scale
                self.add_line(f"wp = wp.moveTo({cx}, {cy}).circle({radius})")
                continue

            if idx == 0:
                sx, sy = point(item_data["Start Point"])
                self.add_line(f"wp = wp.moveTo({sx}, {sy})")
                position = (sx, sy)

            ex, ey = point(item_data["End Point"])
            if item_type == "line":
                if math.dist(position, (ex, ey)) < 1e-6:
                    continue  # a zero-length line cannot be built
                self.add_line(f"wp = wp.lineTo({ex}, {ey})")
            else:
                mx, my = point(item_data["Mid Point"])
                self.add_line(f"wp = wp.threePointArc(({mx}, {my}), ({ex}, {ey}))")
            position = (ex, ey)

        if items and not any(t == "circle" for _, t, _ in items):
            self.add_line("wp = wp.close()")

    def generate_polygon(self, polygon, scale):
        """Draw a regular polygon (hex nuts, bolt heads) from its size across flats."""
        sides = int(polygon["Sides"])
        cx, cy = (v * scale for v in _vec(polygon["Center"], 2))
        # CadQuery wants the corner-to-corner (circumscribed) diameter.
        diameter = _num(polygon["Across Flats"]) * scale / math.cos(math.pi / sides)
        self.add_line(f"wp = wp.center({cx}, {cy}).polygon({sides}, {diameter}).center({-cx}, {-cy})")

    def generate_loops(self, faces_data, scale):
        faces = sorted(faces_data.items(), key=lambda x: int(x[0].split("_")[1]))
        for _, face_data in faces:
            loops = sorted(face_data.items(), key=lambda x: int(x[0].split("_")[1]))
            for _, loop_data in loops:
                self.generate_profile(loop_data, scale)

    def start_workplane(self, euler, trans, offset=0.0):
        """Open a workplane, optionally shifted by *offset* along its own normal."""
        self.add_line(f"wp = cq.Workplane('XY').transformed(")
        self.add_line(f"    offset=({trans[0]}, {trans[1]}, {trans[2]}),")
        self.add_line(f"    rotate=({euler[0]}, {euler[1]}, {euler[2]})")
        self.add_line(f").transformed(offset=(0, 0, {offset}))" if offset else ")")

    def combine(self, part_num, operation, result_var):
        if part_num == "1":
            self.add_line(f"{result_var} = wp")
            return
        op_map = {
            "NewBodyFeatureOperation": "union",
            "JoinFeatureOperation": "union",
            "CutFeatureOperation": "cut",
            "IntersectFeatureOperation": "intersect"
        }
        op_method = op_map.get(operation, "union")
        self.add_line(f"{result_var} = {result_var}.{op_method}(wp)")

    def generate_sketch_extrusion(self, part, part_num, result_var, euler, trans):
        extrusion = part["extrusion"]

        scale = _num(extrusion["sketch_scale"])
        depth_normal = _num(extrusion["extrude_depth_towards_normal"])
        depth_opposite = _num(extrusion.get("extrude_depth_opposite_normal", 0))
        draft_angle = _num(extrusion.get("draft_angle") or 0)

        # A two-sided extrusion starts below the sketch, measured along the sketch normal.
        self.start_workplane(euler, trans, offset=-depth_opposite)
        self.generate_loops(part["sketch"], scale)

        total_depth = depth_normal + depth_opposite
        if draft_angle:
            self.add_line(f"wp = wp.extrude({total_depth}, taper={draft_angle})")
        else:
            self.add_line(f"wp = wp.extrude({total_depth})")

        if "pattern" in part:
            self.generate_pattern(part["pattern"], "wp")

        self.combine(part_num, extrusion["operation"], result_var)

    def generate_revolve(self, part, part_num, result_var, euler, trans):
        revolve = part["revolve"]

        angle = _num(revolve["angle"])
        origin = _in_sketch_plane(revolve["origin"])
        direction = _in_sketch_plane(revolve["axis"])
        axis_end = [o + d for o, d in zip(origin, direction)]

        # Place the part first, then stand the sketch upright (X, Z) inside it, so the
        # Translation Vector means the same as for every other part.
        self.start_workplane(euler, trans)
        self.add_line("wp = wp.transformed(rotate=(90, 0, 0))")
        self.generate_loops(part["revolve_profile"], 1.0)

        self.add_line(
            f"wp = wp.revolve({angle}, ({origin[0]}, {origin[1]}, {origin[2]}), "
            f"({axis_end[0]}, {axis_end[1]}, {axis_end[2]}))"
        )

        if "pattern" in part:
            self.generate_pattern(part["pattern"], "wp")

        self.combine(part_num, revolve["operation"], result_var)

    def generate_hole_feature(self, part, part_num, result_var, euler, trans):
        hole = part["hole_feature"]

        hole_type = hole["hole_type"]
        diameter = _num(hole["diameter"])
        depth = _num(hole["depth"])
        px, py = _vec(hole["position"], 2)

        self.start_workplane(euler, trans)

        radius = diameter / 2
        self.add_line(f"wp = wp.moveTo({px}, {py}).circle({radius}).extrude({depth})")

        # The hole runs from the Translation Vector along the part's normal, so its
        # open end (where a screw head sits) is at "depth".
        frame = (f"cq.Workplane('XY').transformed(offset=({trans[0]}, {trans[1]}, {trans[2]}), "
                 f"rotate=({euler[0]}, {euler[1]}, {euler[2]}))")

        if hole_type == "Counterbore" and "counterbore_diameter" in hole:
            cb_radius = _num(hole["counterbore_diameter"]) / 2
            cb_depth = _num(hole.get("counterbore_depth", diameter / 2))
            self.add_line(f"cb = {frame}.transformed(offset=({px}, {py}, {depth - cb_depth}))")
            self.add_line(f"wp = wp.union(cb.circle({cb_radius}).extrude({cb_depth}))")

        elif hole_type == "Countersink":
            # A cone twice the hole diameter at the surface, narrowing to the hole.
            cs_angle = _num(hole.get("countersink_angle", 82))
            cs_depth = radius / math.tan(math.radians(cs_angle / 2))
            self.add_line(f"cs = {frame}.transformed(offset=({px}, {py}, {depth - cs_depth}))")
            self.add_line(f"cs = cs.circle({radius}).workplane(offset={cs_depth}).circle({diameter}).loft()")
            self.add_line("wp = wp.union(cs)")

        if "pattern" in part:
            self.generate_pattern(part["pattern"], "wp")

        self.add_line(f"{result_var} = {result_var}.cut(wp)")

    def generate_pattern(self, pattern, result_var):
        pattern_type = pattern["type"]
        count = int(pattern["count"])

        if pattern_type == "linear":
            spacing = _num(pattern["spacing"])
            direction = _vec(pattern["direction"], 3)
            mag = math.sqrt(sum(d**2 for d in direction))
            if mag > 0:
                norm_dir = [d / mag for d in direction]
            else:
                norm_dir = [1, 0, 0]

            self.add_line(f"pattern_original = {result_var}")
            self.add_line(f"for i in range(1, {count}):")
            self.indent += 1
            self.add_line(f"offset = ({norm_dir[0]}*{spacing}*i, {norm_dir[1]}*{spacing}*i, {norm_dir[2]}*{spacing}*i)")
            self.add_line(f"{result_var} = {result_var}.union(pattern_original.translate(offset))")
            self.indent -= 1

        elif pattern_type == "polar":
            center = _vec(pattern["center"], 3)
            total_angle = _num(pattern["total_angle"])
            axis = _vec(pattern.get("axis", [0, 0, 1]), 3)

            if abs(total_angle - 360) < 0.01:
                angle_step = total_angle / count
            else:
                angle_step = total_angle / (count - 1) if count > 1 else 0

            axis_end = [center[0] + axis[0], center[1] + axis[1], center[2] + axis[2]]
            self.add_line(f"pattern_original = {result_var}")
            self.add_line(f"for i in range(1, {count}):")
            self.indent += 1
            self.add_line(f"angle = {angle_step} * i")
            self.add_line(f"{result_var} = {result_var}.union(pattern_original.rotate(({center[0]}, {center[1]}, {center[2]}), ({axis_end[0]}, {axis_end[1]}, {axis_end[2]}), angle))")
            self.indent -= 1

    def generate_mirror(self, mirror, result_var):
        plane_map = {"XY": "XY", "XZ": "XZ", "YZ": "YZ"}
        mirror_plane = plane_map.get(mirror["plane"], "XY")
        keep_original = bool(mirror.get("keep_original", True))
        self.add_line(f"{result_var} = {result_var}.mirror(mirrorPlane='{mirror_plane}', union={keep_original})")

    def generate_edge_treatment(self, kind, size, spec, result_var):
        """Fillet or chamfer edges; report (rather than hide) a failure."""
        size = _num(size)
        selector = str(spec.get("edge_selector", "all"))
        # repr() makes the selector an inert string literal in the generated code.
        edges = "edges()" if selector == "all" else f"edges({selector!r})"

        self.add_line("try:")
        self.indent += 1
        self.add_line(f"{result_var} = {result_var}.{edges}.{kind}({size})")
        self.indent -= 1
        self.add_line("except Exception:")
        self.indent += 1
        self.add_line(f"print('WARNING: {kind} of size {size} could not be applied and was skipped')")
        self.indent -= 1

    def get_operation_suffix(self, operation):
        return {
            "NewBodyFeatureOperation": "new",
            "JoinFeatureOperation": "union",
            "CutFeatureOperation": "cut",
            "IntersectFeatureOperation": "intersect"
        }.get(operation, "union")


def generate_cadquery_file(json_input, output_path):
    generator = CadQueryGenerator(json_input)
    code = generator.generate()

    with open(output_path, "w") as f:
        f.write(code)

    return output_path
