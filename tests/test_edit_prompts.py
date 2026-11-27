"""Prompt-driven STEP edits: interpretation, execution and what the API returns."""
import io
import math
from pathlib import Path

import pytest

import helpers
from core import config
from step_editor import edit_rules, step_analyzer, step_executor

PI = math.pi
PLATE = 60 * 40 * 10


@pytest.fixture
def plate():
    return helpers.save_step(helpers.plate_with_hole())


@pytest.fixture
def no_llm(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("This prompt should not need the LLM")
    monkeypatch.setattr(step_executor, "_get_action_from_llm", refuse)


def holes(step_path):
    return sorted(round(g["radius"] * 2, 3)
                  for g in edit_rules.feature_groups(step_analyzer.analyze(step_path)) if g["is_hole"])


def edit(path, prompt):
    return step_executor.execute_edit_from_prompt(path, prompt)


# ─── Interpretation without the LLM ───────────────────────────────────────────

@pytest.mark.parametrize("prompt", [
    "make the hole bigger",              # radius or diameter? left to the LLM
    "make the largest hole 10 mm",       # only one hole, but "10 mm" alone is not a size word
    "add a hole",                         # no size or position
    "move the hole somewhere nicer",
    "make it look better",
    "make the hole as wide as half the plate's width",   # needs reasoning, not "halve the hole"
    "make the plate 3 mm thinner and remove the hole",   # two edits: the LLM handles both
    "make the hole 8 mm, then move it to (20, 20)",
    "make the hole 5mm deep",
])
def test_unclear_prompts_go_to_the_llm(plate, prompt):
    assert edit_rules.interpret(prompt, step_analyzer.analyze(plate)) is None


def test_face_group_context_from_the_ui_is_ignored(plate):
    prompt = "[Face Groups — use these names in your prompt]\n  • mount: f6 (1 face)\n\nmake the hole 8 mm diameter"
    actions = edit_rules.interpret(prompt, step_analyzer.analyze(plate))
    assert actions == [{"action": "resize_hole", "face_id": actions[0]["face_id"], "new_radius": 4.0}]


@pytest.mark.parametrize("prompt, volume, bbox, hole_sizes", [
    ("make the hole 8 mm diameter", PLATE - PI * 16 * 10, [60, 40, 10], [8]),
    ("change the hole diameter to 12mm", PLATE - PI * 36 * 10, [60, 40, 10], [12]),
    ("increase the hole diameter by 2 mm", PLATE - PI * 36 * 10, [60, 40, 10], [12]),
    ("decrease the hole radius by 1 mm", PLATE - PI * 16 * 10, [60, 40, 10], [8]),
    ("make the hole 20% bigger", PLATE - PI * 36 * 10, [60, 40, 10], [12]),
    ("double the hole size", PLATE - PI * 100 * 10, [60, 40, 10], [20]),
    ("remove the hole", PLATE, [60, 40, 10], []),
    ("make the plate 5 mm thicker", 60 * 40 * 15 - PI * 25 * 15, [60, 40, 15], [10]),
    ("make the plate 4mm thinner", 60 * 40 * 6 - PI * 25 * 6, [60, 40, 6], [10]),
    ("Make the hole 8mm", PLATE - PI * 16 * 10, [60, 40, 10], [8]),
    ("make the plate 20mm thick", 60 * 40 * 20 - PI * 25 * 20, [60, 40, 20], [10]),
    ("set the thickness to 12 mm", 60 * 40 * 12 - PI * 25 * 12, [60, 40, 12], [10]),
    ("make it 10 mm longer", 70 * 40 * 10 - PI * 25 * 10, [70, 40, 10], [10]),
    ("move the hole to (15, 20)", PLATE - PI * 25 * 10, [60, 40, 10], [10]),
    ("add a 6 mm hole at (10, 10)", PLATE - PI * 25 * 10 - PI * 9 * 10, [60, 40, 10], [6, 10]),
    ("add a 4 mm hole 3 mm deep at (10, 30)", PLATE - PI * 25 * 10 - PI * 4 * 3, [60, 40, 10], [4, 10]),
    ("add an 8 mm pin 12 mm tall at (45, 20)", PLATE - PI * 25 * 10 + PI * 16 * 12, [60, 40, 22], [10]),
])
def test_simple_prompts_are_exact(plate, no_llm, prompt, volume, bbox, hole_sizes):
    result = edit(plate, prompt)
    assert result["interpreted_by"] == "rules"
    assert result["summary"]
    helpers.assert_geometry(result["step_file"], volume, bbox)
    assert holes(result["step_file"]) == hole_sizes


def test_moved_hole_is_at_the_new_position(plate, no_llm):
    result = edit(plate, "move the hole by 10 mm along x")
    groups = [g for g in edit_rules.feature_groups(step_analyzer.analyze(result["step_file"])) if g["is_hole"]]
    assert len(groups) == 1
    assert groups[0]["center"][0] == pytest.approx(40, abs=1e-3)
    assert groups[0]["center"][1] == pytest.approx(20, abs=1e-3)


def test_edits_that_change_nothing_are_reported(plate, no_llm):
    with pytest.raises(ValueError, match="did not change"):
        edit(plate, "move the hole to the centre")


def test_floating_boss_is_refused(plate, no_llm):
    with pytest.raises(ValueError, match="separate"):
        edit(plate, "add an 8 mm pin 12 mm tall at (100, 20)")


def test_edits_chain_on_the_previous_result(plate, no_llm):
    first = edit(plate, "make the hole 8 mm diameter")
    second = edit(first["step_file"], "make the plate 5 mm thicker")
    helpers.assert_geometry(second["step_file"], 60 * 40 * 15 - PI * 16 * 15, [60, 40, 15])


# ─── LLM answers are checked before they run ─────────────────────────────────

def _llm_says(monkeypatch, actions):
    monkeypatch.setattr(step_executor, "_get_action_from_llm", lambda *a, **k: actions)


def _guard(plate, prompt, new_radius):
    features = step_analyzer.analyze(plate)
    face = features["cylinders"][0]["id"]
    action = {"action": "resize_hole", "face_id": face, "new_radius": new_radius}
    return step_executor._validate_and_guard_actions([action], prompt, features)[0]["new_radius"]


@pytest.mark.parametrize("prompt, llm_radius, expected", [
    ("set the bore diameter to 8", 8, 4),                    # diameter given as radius
    ("increase the hole diameter to 14 mm", 7, 7),           # "to" is absolute, keep it
    ("increase the hole diameter by 2 mm", 2, 6),            # delta returned as the size
    ("increase the hole diameter by 2 mm", 4, 6),            # wrong direction
    ("decrease the hole radius by 1 mm", 6, 4),
    ("make the hole 20% bigger", 6, 6),                      # percent is not mm
])
def test_llm_resize_answers_are_corrected(plate, prompt, llm_radius, expected):
    assert _guard(plate, prompt, llm_radius) == pytest.approx(expected)


def test_llm_empty_answer_explains_what_is_supported(plate, monkeypatch):
    _llm_says(monkeypatch, [])
    with pytest.raises(ValueError, match="Simple edits work without AI"):
        edit(plate, "turn it into a teapot")


# ─── API ──────────────────────────────────────────────────────────────────────

def test_api_returns_the_edited_model_and_its_new_features(client, plate, no_llm):
    response = client.post("/api/v1/edit/from-step", data={
        "file": (io.BytesIO(Path(plate).read_bytes()), "plate.step"),
        "prompt": "make the hole 6 mm diameter",
    })
    assert response.status_code == 200, response.get_json()
    body = response.get_json()
    assert body["interpreted_by"] == "rules"
    assert body["summary"] == [f"Hole {body['actions'][0]['face_id']}: diameter 10 → 6 mm"]
    # Features describe the edited file, not the upload.
    assert [c["diameter_mm"] for c in body["features"]["cylinders"]] == [6.0]
    # The edited model can be fetched and read back.
    step = client.get(body["step_url"])
    assert step.status_code == 200 and b"ISO-10303-21" in step.data
    name = Path(body["step_file"]).name
    params = client.get(f"/api/v1/parameters/ocp/{name}").get_json()
    assert [c["diameter_mm"] for c in params["features"]["cylinders"]] == [6.0]


def test_api_reports_impossible_edits_as_client_errors(client, plate, no_llm):
    response = client.post("/api/v1/edit/from-step", data={
        "file": (io.BytesIO(Path(plate).read_bytes()), "plate.step"),
        "prompt": "move the hole to the centre",
    })
    assert response.status_code == 422
    assert "did not change" in response.get_json()["message"]
