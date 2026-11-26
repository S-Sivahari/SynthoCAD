import pytest

from core import brep_generator
from services import gemini_service
from services.gemini_service import GeminiQuotaError, call_gemini


class Response:
    def __init__(self, status, body):
        self.status_code, self.body = status, body

    def json(self):
        return self.body

    def raise_for_status(self):
        pass


def rate_limited(retry_delay=None, quota_id="PerMinute"):
    details = [{"violations": [{"quotaId": quota_id, "quotaValue": "20"}]}]
    if retry_delay:
        details.append({"retryDelay": retry_delay})
    return Response(429, {"error": {"details": details}})


OK = Response(200, {"candidates": [{"finishReason": "STOP", "content": {"parts": [{"text": "hi"}]}}]})
DAILY = rate_limited("63976s", "GenerateRequestsPerDayPerProjectPerModel-FreeTier")


@pytest.fixture
def api(monkeypatch):
    """Queue HTTP responses; record the requests and sleeps."""
    state = {"responses": [], "requests": 0, "sleeps": []}

    def post(*args, **kwargs):
        state["requests"] += 1
        return state["responses"].pop(0)

    monkeypatch.setattr(gemini_service.requests, "post", post)
    monkeypatch.setattr(gemini_service.time, "sleep", state["sleeps"].append)
    return state


def test_daily_quota_fails_at_once_with_a_clear_message(api):
    api["responses"] = [DAILY]

    with pytest.raises(GeminiQuotaError) as error:
        call_gemini("x")

    assert "20 requests per day" in str(error.value)
    assert "17h 46m" in str(error.value)
    assert api["requests"] == 1 and api["sleeps"] == []


def test_short_rate_limit_is_waited_out(api):
    api["responses"] = [rate_limited("7s"), OK]

    assert call_gemini("x") == "hi"
    assert api["sleeps"] == [7.0]


def test_long_wait_is_not_sat_through(api):
    api["responses"] = [rate_limited("600s")]

    with pytest.raises(GeminiQuotaError, match="10m"):
        call_gemini("x")

    assert api["sleeps"] == []


def test_repeated_rate_limit_gives_up_without_outer_retries(api):
    api["responses"] = [rate_limited(), rate_limited(), rate_limited()]

    with pytest.raises(GeminiQuotaError):
        call_gemini("x")

    assert api["requests"] == 3 and api["sleeps"] == [10, 20]


def test_truncated_answer_is_rejected(api):
    api["responses"] = [Response(200, {"candidates": [{"finishReason": "MAX_TOKENS"}]})]

    with pytest.raises(gemini_service.GeminiResponseError, match="cut off"):
        call_gemini("x")


def test_generation_reports_quota_to_the_user(api, client):
    api["responses"] = [DAILY]

    response = client.post("/api/v1/generate/from-prompt", json={
        "prompt": "Create an L bracket with 50mm legs and 5mm thickness"})

    assert response.status_code == 400
    assert "daily Gemini quota" in response.get_json()["error"]["message"]
    assert api["requests"] == 1


def test_brep_reports_quota_to_the_user(api, client):
    api["responses"] = [DAILY]

    response = client.post("/api/v1/generate/brep", json={"prompt": "a plate with holes"})

    assert response.status_code == 429
    assert "daily Gemini quota" in response.get_json()["error"]
    assert api["requests"] == 1
