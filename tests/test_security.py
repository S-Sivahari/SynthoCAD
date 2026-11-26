from pathlib import Path

import pytest

import helpers
from core import config


@pytest.mark.parametrize("url", [
    "/outputs/%2e%2e/.env",
    "/outputs/step/%2e%2e/%2e%2e/.env",
    "/outputs/logs/api.log",
    "/outputs/step/../logs/api.log",
    "/api/v1/templates/item/%2e%2e/backend/core/scl_schema",
    "/api/v1/templates/%2e%2e/outputs",
    "/%2e%2e/.env",
])
def test_files_outside_public_folders_are_not_served(client, workspace, url):
    (workspace / ".env").write_text("GEMINI_API_KEY=secret-value")
    (config.LOGS_DIR / "api.log").write_text("secret-value")

    response = client.get(url)

    assert response.status_code in (308, 400, 404)
    assert b"secret-value" not in response.data


def test_generated_files_are_served(client):
    (config.STEP_OUTPUT_DIR / "part.step").write_text("data")
    assert client.get("/outputs/step/part.step").status_code == 200


@pytest.mark.parametrize("origin, status", [
    ("https://evil.example", 403),
    ("null", 403),
    ("http://localhost:5000", 200),
    ("http://127.0.0.1:8000", 200),
])
def test_state_changing_requests_check_origin(client, origin, status):
    response = client.post(
        "/api/v1/cleanup/cleanup", json={"dry_run": True}, headers={"Origin": origin}
    )
    assert response.status_code == status


def test_foreign_host_is_refused(app):
    client = app.test_client()
    assert client.get("/api/v1/health", base_url="http://evil.example:5000").status_code == 403
    assert client.get("/api/v1/health", base_url="http://127.0.0.1:5000").status_code == 200


def test_server_listens_locally_by_default():
    from utils import security

    assert security.bind_host() == "127.0.0.1"


def test_viewer_ignores_requested_executable_and_outside_paths(client):
    response = client.post(
        "/api/v1/viewer/open", json={"step_file": "/etc/hosts", "freecad_path": "/bin/sh"}
    )
    assert response.status_code == 404


def test_preview_by_name_refuses_paths(client):
    response = client.post("/api/v1/edit/preview-by-name", json={"filename": "../../x.step"})
    assert response.status_code == 400


@pytest.mark.parametrize("output_name", [None, "y'); {payload} #", "../../escape"])
def test_text_in_cad_json_cannot_run_as_code(client, workspace, output_name):
    marker = workspace / "pwned"
    payload = f"open({str(marker)!r},'w').close()"
    data = helpers.box_model()
    data["final_name"] = f"a'); {payload} #"
    data["parts"]["part_1"]["description"]["name"] = f"x\n{payload}\r{payload}"
    data["parts"]["part_1"]["post_processing"] = [
        {"radius": 1, "edge_selector": f"a').x(); {payload} #"}
    ]

    response = client.post("/api/v1/generate/from-json", json={
        "json": data,
        "output_name": output_name and output_name.format(payload=payload),
    })

    assert response.status_code == 200, response.get_json()
    assert not marker.exists()
    result = response.get_json()
    assert Path(result["step_file"]).parent == config.STEP_OUTPUT_DIR
    assert any("fillet" in warning for warning in result["warnings"])
