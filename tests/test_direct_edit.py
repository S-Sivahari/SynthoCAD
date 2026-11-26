"""Parameters-panel edits applied straight to the geometry."""
import cadquery as cq
import pytest

import helpers
from helpers import PI, plate_with_hole
from core import config
from step_editor import step_analyzer
from step_editor.direct_edit import apply_parameter_updates

PLATE = 60 * 40 * 10


def box():
    return cq.Workplane("XY").box(60, 40, 10, centered=False)


def boss():
    return box().faces(">Z").workplane(centerOption="CenterOfBoundBox").circle(8).extrude(12)


def blind_hole():
    return box().faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(10, depth=4)


def tube():
    return cq.Workplane("XY").circle(20).circle(10).extrude(30)


def stacked_hole():
    """One hole whose surface is split into two faces."""
    def layer(height):
        slab = cq.Workplane("XY").box(60, 40, height, centered=False)
        return slab.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(10)

    return layer(10).union(layer(5).translate((0, 0, 10)), clean=False)


def first_cylinder(features):
    return features["cylinders"][0]


def outer(features):
    return next(c for c in features["cylinders"] if not c["is_hole"])


def inner(features):
    return next(c for c in features["cylinders"] if c["is_hole"])


def top(features):
    return next(p for p in features["planes"] if p["normal"][2] and p["location"][2] > 9)


def radius(value):
    return lambda face: {"radius_mm": value}


def move_x(x):
    return lambda face: {"location": [x, face["location"][1], face["location"][2]]}


def move_z(z):
    return lambda face: {"location": [face["location"][0], face["location"][1], z]}


def dims(first=None, second=None):
    return lambda face: {"dims": [first or face["dims"][0], second or face["dims"][1]]}


def run(solid, pick, change):
    path = helpers.save_step(solid)
    face = pick(step_analyzer.analyze(path))
    kind = "plane" if "normal" in face else "cylinder"
    return apply_parameter_updates(path, [{"id": face["id"], "type": kind, **change(face)}])


@pytest.mark.parametrize("solid, pick, change, volume, bbox", [
    pytest.param(plate_with_hole, first_cylinder, radius(3), PLATE - PI * 90, (60, 40, 10), id="shrink hole"),
    pytest.param(plate_with_hole, first_cylinder, radius(8), PLATE - PI * 640, (60, 40, 10), id="grow hole"),
    pytest.param(plate_with_hole, first_cylinder, move_x(15), PLATE - PI * 250, (60, 40, 10), id="move hole"),
    pytest.param(plate_with_hole, first_cylinder, lambda f: {**move_x(15)(f), "radius_mm": 3},
                 PLATE - PI * 90, (60, 40, 10), id="move and resize hole"),
    pytest.param(blind_hole, first_cylinder, radius(7), PLATE - PI * 196, (60, 40, 10), id="grow blind hole"),
    pytest.param(blind_hole, first_cylinder, radius(2), PLATE - PI * 16, (60, 40, 10), id="shrink blind hole"),
    pytest.param(boss, first_cylinder, radius(10), PLATE + PI * 1200, (60, 40, 22), id="grow boss"),
    pytest.param(boss, first_cylinder, radius(4), PLATE + PI * 192, (60, 40, 22), id="shrink boss"),
    pytest.param(boss, first_cylinder, move_x(15), PLATE + PI * 768, (60, 40, 22), id="move boss"),
    pytest.param(tube, outer, radius(25), PI * 525 * 30, (50, 50, 30), id="grow tube"),
    pytest.param(tube, outer, radius(15), PI * 125 * 30, (30, 30, 30), id="shrink tube"),
    pytest.param(tube, inner, radius(15), PI * 175 * 30, (40, 40, 30), id="grow bore"),
    pytest.param(tube, inner, radius(5), PI * 375 * 30, (40, 40, 30), id="shrink bore"),
    pytest.param(stacked_hole, first_cylinder, radius(3), PLATE * 1.5 - PI * 135, (60, 40, 15), id="split hole"),
    pytest.param(plate_with_hole, top, dims(70), 70 * 400 - PI * 250, (70, 40, 10), id="longer"),
    pytest.param(plate_with_hole, top, dims(second=30), 60 * 300 - PI * 250, (60, 30, 10), id="narrower"),
    pytest.param(box, top, dims(70, 50), 70 * 500, (70, 50, 10), id="longer and wider"),
    pytest.param(plate_with_hole, top, move_z(15), PLATE * 1.5 - PI * 375, (60, 40, 15), id="thicker"),
    pytest.param(plate_with_hole, top, move_z(6), 60 * 40 * 6 - PI * 150, (60, 40, 6), id="thinner"),
])
def test_edit_changes_only_what_was_asked(solid, pick, change, volume, bbox):
    helpers.assert_geometry(run(solid(), pick, change), volume, bbox)


@pytest.mark.parametrize("solid, pick, change, reason", [
    pytest.param(lambda: box().edges("|Z").fillet(5), first_cylinder, radius(8), "only part", id="fillet"),
    pytest.param(box, top, move_x(99), "normal", id="sideways plane"),
    pytest.param(plate_with_hole, first_cylinder, lambda f: {"location": [500, 500, 0]},
                 "no material", id="hole off the part"),
])
def test_unsupported_edit_is_rejected_cleanly(solid, pick, change, reason):
    with pytest.raises(ValueError, match=reason):
        run(solid(), pick, change)

    assert [p.name for p in config.STEP_OUTPUT_DIR.glob("*.step")] == ["input.step"]
