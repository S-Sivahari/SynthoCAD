"""Bugs that once produced a wrong model without any error message."""
import json
import os

import cadquery as cq
import pytest

import helpers
from helpers import PI
from core import config, main
from core.brep_engine import BRepEngine
from core.geometry_check import check_step
from core.request_check import hole_problems, missing_lengths, requested_holes, requested_lengths
from services import template_catalog_service as catalog
from step_editor import step_analyzer, step_executor
from step_editor.shape_recognizer import ShapeRecognizer


def build(pipeline, data):
    result = pipeline.process_from_json(data, open_freecad=False)
    assert result["status"] == "success", result
    return result


def extruded(loop, depth, operation="NewBodyFeatureOperation", euler=(0, 0, 0), at=(0, 0, 0), opposite=0):
    made = helpers.part(
        sketch={"face_1": {"loop_1": loop}},
        extrusion={
            "extrude_depth_towards_normal": depth, "extrude_depth_opposite_normal": opposite,
            "sketch_scale": 1, "operation": operation,
        },
    )
    made["coordinate_system"] = {"Euler Angles": list(euler), "Translation Vector": list(at)}
    return made


def circle(x, y, radius):
    return {"circle_1": {"Center": [x, y], "Radius": radius}}


# ─── SCL JSON → solid ─────────────────────────────────────────────────────────

def test_parts_run_in_numeric_order(pipeline):
    """part_10 used to run before part_2, so a late cut came too early."""
    parts = [helpers.box_part(10, 10, 10)]
    parts += [extruded(helpers.polygon([(10 * i, 0), (10 * i + 10, 0), (10 * i + 10, 10), (10 * i, 10)]),
                       10, "JoinFeatureOperation") for i in range(1, 9)]
    parts.append(extruded(helpers.polygon([(0, 0), (90, 0), (90, 10), (0, 10)]), 5, "CutFeatureOperation"))

    result = build(pipeline, helpers.model("Order", *parts))

    helpers.assert_geometry(result["step_file"], 90 * 10 * 5, (90, 10, 5))


def test_edges_numbered_per_kind_follow_the_outline(pipeline):
    """line_1, line_2, arc_1, line_3 used to be drawn as line, arc, line, line."""
    slot_end = {
        "line_1": helpers.line((0, 0), (0, 20)),
        "line_2": helpers.line((0, 20), (-30, 20)),
        "arc_1": {"Start Point": [-30, 20], "Mid Point": [-40, 10], "End Point": [-30, 0]},
        "line_3": helpers.line((-30, 0), (0, 0)),
    }
    result = build(pipeline, helpers.model("Slot", extruded(slot_end, 5)))

    helpers.assert_geometry(result["step_file"], (600 + PI * 50) * 5, (40, 20, 5))


def test_two_sided_extrusion_follows_the_rotated_sketch(pipeline):
    data = helpers.model("TwoSided", extruded(circle(0, 0, 5), 10, euler=(90, 0, 0), opposite=20))

    geometry = build(pipeline, data)["geometry"]

    # [90, 0, 0] points the sketch normal at -Y.
    assert geometry["range_mm"][1] == helpers.pytest_approx([-10, 20], abs=0.01)
    assert geometry["range_mm"][2] == helpers.pytest_approx([-5, 5], abs=0.01)


def test_revolve_translation_uses_world_axes(pipeline):
    data = helpers.revolve_model([(0, 0), (10, 0), (10, 5), (0, 5)])
    data["parts"]["part_1"]["coordinate_system"]["Translation Vector"] = [0, 0, 30]

    geometry = build(pipeline, data)["geometry"]

    assert geometry["range_mm"][2] == helpers.pytest_approx([30, 35], abs=0.01)


def test_hexagon_is_sized_across_flats(pipeline):
    hexagon = {"polygon_1": {"Center": [0, 0], "Sides": 6, "Across Flats": 13}}

    result = build(pipeline, helpers.model("Hex", extruded(hexagon, 6)))

    assert result["geometry"]["volume_mm3"] == helpers.pytest_approx(13 * 13 * 3 ** 0.5 / 2 * 6, abs=0.1)


def test_cut_in_empty_space_is_reported(pipeline):
    miss = extruded(circle(200, 200, 3), 10, "CutFeatureOperation")

    result = build(pipeline, helpers.model("Miss", helpers.box_part(30, 20, 10), miss))

    assert any("removes no material" in w for w in result["warnings"]), result["warnings"]


# ─── Comparing the model with the request ─────────────────────────────────────

def test_missing_dimension_is_detected():
    plate = helpers.save_step(helpers.plate_with_hole())

    assert missing_lengths("a 60 x 40 x 10 mm plate with a 10 mm hole", plate) == []
    assert missing_lengths("a 60 x 40 x 27 mm plate", plate) == [27]


def test_counts_are_not_dimensions():
    assert 6 not in requested_lengths("a flange 80 mm in diameter with 6 holes")


@pytest.mark.parametrize("prompt, expected", [
    ("a plate with four 8 mm holes 10 mm from each edge", [(4, 8)]),
    ("eight 10 mm bolt holes on a 95 mm bolt circle", [(8, 10)]),
    ("a 10 mm plate with holes", []),
    ("4 x 5 mm diameter mounting holes", [(4, 5)]),
])
def test_requested_hole_count(prompt, expected):
    assert requested_holes(prompt) == expected


def test_missing_holes_are_counted():
    plate = helpers.save_step(helpers.plate_with_hole())

    assert hole_problems("a plate with two 10 mm holes", plate)


def blind_plate(x):
    plate = cq.Workplane("XY").box(60, 40, 10, centered=False)
    return plate.cut(cq.Workplane("XY", origin=(0, 0, 5)).pushPoints([(x, 10), (60 - x, 10)]).circle(3).extrude(9))


def test_holes_that_stop_half_way_are_reported():
    plate = helpers.save_step(blind_plate(10))

    assert "do not go all the way through" in hole_problems("a plate with two 6 mm holes", plate)[0]
    assert hole_problems("a plate with two 6 mm holes 5 mm deep", plate) == []


def test_hole_running_along_a_surface_is_reported():
    block = cq.Workplane("XY").box(50, 50, 50, centered=(True, True, False))
    channel = block.cut(cq.Workplane("YZ").circle(10).extrude(60, both=True))

    assert "breaks out" in hole_problems("a cube with a 20 mm hole through the middle", helpers.save_step(channel))[0]


def test_distance_from_the_edge_is_checked():
    plate = helpers.save_step(helpers.plate_with_hole())

    assert hole_problems("a hole 20 mm from the edge", plate) == []
    assert hole_problems("a hole 8 mm from each edge", plate) == ["No hole is 8 mm from an edge, as requested."]


def test_brep_pattern_reports_copies_outside_the_part():
    """Four corner holes sent as one diagonal line: two of them cut thin air."""
    history = BRepEngine().execute_sequence([
        {"type": "create_box", "params": {"length": 100, "width": 60, "height": 10}},
        {"type": "loop_pattern", "pattern": "linear", "action": "cut", "instances": 4,
         "tool": {"type": "cylinder", "params": {"radius": 4, "height": 10, "origin": [-40, -20, 0]}},
         "linear": {"step": [80, 40, 0]}},
    ])

    assert any("2 of the 4 copies" in w for w in history[-1]["ineffective"])
    # The box stands on the XY plane: Z is up.
    assert history[-1]["geometry"]["range_mm"][2] == [0, 10]


def test_wrong_size_is_retried_with_feedback(pipeline, monkeypatch):
    answers = [helpers.box_model(length=50), helpers.box_model(length=30)]
    prompts = []

    def call(prompt, **kwargs):
        prompts.append(prompt)
        return json.dumps(answers.pop(0))

    monkeypatch.setattr(main, "call_gemini", call)
    result = pipeline.process_from_prompt(
        "Create a chamfer-free rectangular block 30mm long 20mm wide 10mm high with square edges and no holes",
        open_freecad=False)

    assert result["status"] == "success", result
    if len(prompts) == 2:  # a plain box may be recognised without the AI
        assert "30" in prompts[1]
    assert result["geometry"]["bbox_mm"] == [30, 20, 10]


# ─── Editing ──────────────────────────────────────────────────────────────────

def volume(result):
    path = result.get("output_step") or result.get("output_file") or result.get("step_file")
    return check_step(str(path))["volume_mm3"]


def test_second_action_finds_the_face_after_the_first(monkeypatch):
    """Thinning the plate first used to leave a plug of the old thickness in the hole."""
    plate = helpers.save_step(helpers.plate_with_hole())
    features = step_analyzer.analyze(plate)
    hole = features["cylinders"][0]
    top = next(f for f in features["planes"] if f["normal"][2] > 0.9)
    monkeypatch.setattr(step_executor, "_get_action_from_llm", lambda *a, **k: [
        {"action": "extrude_face", "face_id": top["id"], "distance": -2},
        {"action": "defeature", "face_id": hole["id"]},
    ])

    result = step_executor.execute_edit_from_prompt(plate, "make it thinner by 2 mm and remove the hole")

    assert volume(result) == helpers.pytest_approx(60 * 40 * 8)


def test_fillet_by_prompt():
    plate = helpers.save_step(helpers.plate_with_hole())

    result = step_executor.execute_edit_from_prompt(plate, "fillet the vertical edges by 2 mm")

    # Four vertical corners lose (4 - pi) / 4 * r^2 each.
    expected = 24000 - PI * 25 * 10 - (4 - PI) * 4 * 10
    assert volume(result) == helpers.pytest_approx(expected, abs=2)


def test_impossible_fillet_fails_clearly():
    plate = helpers.save_step(helpers.plate_with_hole())

    with pytest.raises(Exception):
        step_executor.execute_edit_from_prompt(plate, "fillet all edges by 30 mm")


# ─── Shape names ──────────────────────────────────────────────────────────────

def test_channel_with_holes_is_not_a_splined_shaft():
    channel = cq.Workplane("XY").box(80, 40, 30).faces(">Z").workplane().rect(80, 32).cutBlind(-26)
    channel = channel.faces("<Z").workplane().pushPoints([(-20, 0), (20, 0)]).hole(6)

    blocks = ShapeRecognizer().recognize(helpers.save_step(channel))

    assert "splined_shaft" not in [b["shape_type"] for b in blocks]


# ─── Template catalog ─────────────────────────────────────────────────────────

def test_reading_the_catalog_does_not_rewrite_it(tmp_path, monkeypatch):
    templates = tmp_path / "templates"
    templates.mkdir()
    (templates / "box.json").write_text(json.dumps(helpers.box_model()))
    monkeypatch.setattr(config, "BASE_DIR", tmp_path)
    monkeypatch.setattr(config, "TEMPLATES_DIR", templates)

    catalog.refresh_catalog()
    saved = config.JSON_OUTPUT_DIR / "template_catalog.json"
    os.utime(saved, (1, 1))
    catalog.refresh_catalog()

    assert saved.stat().st_mtime == 1
