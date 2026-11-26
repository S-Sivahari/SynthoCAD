import io
from pathlib import Path

import helpers
from helpers import PI
from core import config
from core.geometry_check import check_step


def upload(client, data, name="my part.stp", endpoint="/api/v1/edit/upload"):
    return client.post(endpoint, data={"file": (io.BytesIO(data), name)})


def plate_bytes():
    return Path(helpers.save_step(helpers.plate_with_hole())).read_bytes()


def test_uploads_never_collide(client):
    data = plate_bytes()
    first = upload(client, data).get_json()["filename"]
    second = upload(client, data).get_json()["filename"]
    assert first != second


def test_parameter_panel_regenerates_an_uploaded_file(client):
    name = upload(client, plate_bytes()).get_json()["filename"]
    features = client.get(f"/api/v1/parameters/ocp/{name}").get_json()["features"]

    result = client.post(f"/api/v1/parameters/regenerate-ocp/{name}", json={"updates": [
        {"id": features["cylinders"][0]["id"], "type": "cylinder", "radius_mm": 8}
    ]}).get_json()

    assert result["status"] == "success", result
    helpers.assert_geometry(result["step_file"], 24000 - PI * 640, (60, 40, 10))


def test_regenerate_works_without_freecad_and_restores_source_on_failure(client):
    client.post("/api/v1/generate/from-json", json={"json": helpers.box_model("Legacy")})
    url = "/api/v1/parameters/regenerate/Legacy_generated.py"

    good = client.post(url, json={"parameters": {"extrude_1_depth": 25}})
    assert good.status_code == 200, good.get_json()
    assert check_step(good.get_json()["step_file"])["volume_mm3"] == helpers.pytest_approx(15000)

    source = config.PY_OUTPUT_DIR / "Legacy_generated.py"
    before = source.read_text()
    bad = client.post(url, json={"parameters": {"lineTo_1_x": 0}})
    assert bad.status_code == 500
    assert source.read_text() == before


def test_preview_renders_seven_views(client):
    response = upload(client, plate_bytes(), "p.step", "/api/v1/edit/preview")
    assert len(response.get_json()["image_urls"]) == 7
