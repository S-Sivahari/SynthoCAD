import json
from pathlib import Path

import pytest

import helpers
from helpers import PI
from core import brep_generator, main
from core.main import _basic_shape_from_prompt
from core.schema_loader import build_generation_prompt

PROMPT = "Create a box 30mm long 20mm wide 10mm high"
DISC = [(0, 0), (40, 0), (40, 10), (0, 10)]


def stub_llm(monkeypatch, *answers):
    """Replace Gemini with queued answers; returns the calls that were made."""
    queue, calls = list(answers), []

    def call(prompt, **kwargs):
        calls.append((prompt, kwargs))
        answer = queue.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return answer

    monkeypatch.setattr(main, "call_gemini", call)
    return calls


def empty_model():
    box = helpers.box_part(10, 10, 10)
    return helpers.model("Empty", box, helpers.box_part(10, 10, 10, "CutFeatureOperation"))


@pytest.mark.parametrize("axis, volume, bbox", [
    ((0, 0, 1), PI * 1600 * 10, (80, 80, 10)),
    ((0, 1, 0), PI * 1600 * 10, (80, 80, 10)),
    ((1, 0, 0), PI * 100 * 40, (40, 20, 20)),
])
def test_revolve_produces_a_solid(pipeline, axis, volume, bbox):
    result = pipeline.process_from_json(helpers.revolve_model(DISC, axis), open_freecad=False)

    assert result["status"] == "success", result
    helpers.assert_geometry(result["step_file"], volume, bbox)


def test_revolved_ring_with_offset_origin(pipeline):
    ring = helpers.revolve_model([(10, 0), (20, 0), (20, 10), (10, 10)], origin=(0, 0, 5))
    result = pipeline.process_from_json(ring, open_freecad=False)

    helpers.assert_geometry(result["step_file"], PI * 300 * 10, (40, 40, 10))


@pytest.mark.parametrize("field", ["sketch", "revolve_profile"])
def test_loops_missing_their_face_are_repaired(pipeline, field):
    data = helpers.box_model() if field == "sketch" else helpers.revolve_model(DISC)
    data["parts"]["part_1"][field] = data["parts"]["part_1"][field]["face_1"]

    result = pipeline.process_from_json(data, open_freecad=False)

    assert result["status"] == "success", result


def test_empty_geometry_is_an_error_and_keeps_the_previous_file(pipeline):
    good = pipeline.process_from_json(helpers.box_model("Keep"), open_freecad=False)
    before = Path(good["step_file"]).read_bytes()

    broken = empty_model()
    broken["final_name"] = "Keep"
    result = pipeline.process_from_json(broken, open_freecad=False)

    assert result["status"] == "error"
    assert "no solid" in result["error"]["message"]
    assert Path(good["step_file"]).read_bytes() == before


def test_prompt_uses_millimetres_only():
    prompt = build_generation_prompt()
    for phrase in ("0.0-1.0", "normalized coordinates", "normalized space", "normalized units"):
        assert phrase not in prompt.lower()
    assert '"sketch_scale" is always 1' in prompt


def test_retries_with_feedback_until_geometry_is_valid(pipeline, monkeypatch):
    calls = stub_llm(
        monkeypatch, "not json", json.dumps(empty_model()), json.dumps(helpers.box_model())
    )

    result = pipeline.process_from_prompt(PROMPT, open_freecad=False)

    assert result["status"] == "success" and result["attempts"] == 3
    assert "no solid" in calls[2][0]
    assert calls[0][1]["json_mode"] and calls[0][1]["max_tokens"] >= 32768


def test_scaled_sketches_are_rejected(pipeline, monkeypatch):
    scaled = helpers.model("Scaled", helpers.box_part(1, 1, 1, scale=20))
    stub_llm(monkeypatch, json.dumps(scaled), json.dumps(helpers.box_model()))

    result = pipeline.process_from_prompt(PROMPT, open_freecad=False)

    assert result["status"] == "success" and result["attempts"] == 2


def test_basic_shape_is_built_locally_when_llm_is_down(pipeline, monkeypatch):
    calls = stub_llm(monkeypatch, RuntimeError("network down"))

    result = pipeline.process_from_prompt(PROMPT, open_freecad=False)

    assert result["generation_mode"] == "basic_shape_fallback"
    assert "network down" in result["warnings"][0]
    assert len(calls) == 1


def test_fallback_never_drops_features(pipeline, monkeypatch):
    stub_llm(monkeypatch, RuntimeError("network down"))

    result = pipeline.process_from_prompt(PROMPT + " with a 5mm hole", open_freecad=False)

    assert result["status"] == "error"
    assert result["error"]["code"] == "LLM_001"


@pytest.mark.parametrize("prompt", [
    "Create a stepped shaft: 30mm diameter for 40mm of length, then 20mm diameter for 30mm",
    "Create a shaft 30mm diameter for 40mm then 20mm diameter for 30mm",
    "Create a rectangular plate 60mm long, 40mm wide, 10mm thick with a 10mm hole",
    "Create a box 10mm 20mm 30mm 5mm",
])
def test_fallback_refuses_complex_requests(prompt):
    assert _basic_shape_from_prompt(prompt) is None


@pytest.mark.parametrize("prompt, name", [
    ("Create a cylinder 20mm diameter and 50mm height", "Cylinder_D20_H50"),
    ("Create a cylinder with diameter 20mm, 50mm tall", "Cylinder_D20_H50"),
    ("Create a cylinder of radius 10 and height 20", "Cylinder_D20_H20"),
    ("Create a 10mm radius cylinder, 20mm tall", "Cylinder_D20_H20"),
    (PROMPT, "Box_30x20x10"),
    ("Create a box with length 30 width 20 height 10", "Box_30x20x10"),
    ("Create a 20mm cube please", "Box_20x20x20"),
    ("Create a tube with 40mm outer diameter, 30mm inner diameter and 60mm length",
     "Tube_OD40_ID30_H60"),
])
def test_fallback_reads_dimensions(prompt, name):
    assert _basic_shape_from_prompt(prompt)["final_name"] == name


def test_brep_retries_with_feedback(monkeypatch):
    box = {"type": "create_box", "params": {"length": 10, "width": 10, "height": 10}}
    cut_all = {"type": "boolean_cut", "tool": {
        "type": "box", "params": {"length": 20, "width": 20, "height": 20}}}
    answers, prompts = [json.dumps([box, cut_all]), json.dumps([box])], []

    def call(prompt, **kwargs):
        prompts.append(prompt)
        return answers.pop(0)

    monkeypatch.setattr(brep_generator, "call_gemini", call)

    result = brep_generator.BRepGenerator().run_generation_loop("a box")

    assert result["status"] == "success" and result["attempts"] == 2
    assert "previous sequence failed" in prompts[1]
