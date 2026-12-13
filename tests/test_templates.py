"""Every prebuilt template must be valid and build. Run with: pytest -m slow"""
import json

import pytest

from conftest import ROOT
from core.geometry_check import check_step
from services.template_asset_builder import _normalize_template_primitives
from validators.json_validator import repair_json, validate_json_detailed


FOLDER = ROOT / "templates"
TEMPLATES = sorted(FOLDER.rglob("*.json"))


def load(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return repair_json(_normalize_template_primitives(data))[0]


def test_every_template_matches_the_schema():
    errors = {path.name: result["errors"] for path in TEMPLATES
              if not (result := validate_json_detailed(load(path)))["valid"]}

    assert errors == {}


@pytest.mark.slow
@pytest.mark.parametrize("data", [
    pytest.param(load(path), id=path.relative_to(FOLDER).as_posix()[:-5]) for path in TEMPLATES
])
def test_template_builds_a_solid(pipeline, data):
    result = pipeline.process_from_json(data, open_freecad=False)

    assert result["status"] == "success", result
    check_step(result["step_file"])
