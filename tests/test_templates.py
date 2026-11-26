"""Build every schema-valid template. Run with: pytest -m slow"""
import json

import pytest

from conftest import ROOT
from core.geometry_check import check_step
from services.template_asset_builder import _normalize_template_primitives
from validators.json_validator import repair_json, validate_json_detailed

# Templates that pass the schema but produce empty or invalid geometry.
KNOWN_BROKEN = {
    "mechanical/swivel_caster",
}


def valid_templates():
    folder = ROOT / "templates"
    for path in sorted(folder.rglob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        data = repair_json(_normalize_template_primitives(data))[0]
        if validate_json_detailed(data)["valid"]:
            template_id = path.relative_to(folder).as_posix()[:-5]
            marks = [pytest.mark.xfail(reason="known broken template")] if template_id in KNOWN_BROKEN else []
            yield pytest.param(data, id=template_id, marks=marks)


@pytest.mark.slow
@pytest.mark.parametrize("data", list(valid_templates()))
def test_template_builds_a_solid(pipeline, data):
    result = pipeline.process_from_json(data, open_freecad=False)

    assert result["status"] == "success", result
    check_step(result["step_file"])
