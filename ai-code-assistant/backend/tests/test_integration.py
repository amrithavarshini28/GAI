"""
test_integration.py
-------------------
Integration tests for the Flask endpoints in app.py.

These tests use the `client` fixture from conftest.py and mock `ai_engine`
functions with `unittest.mock.patch` so no live OpenRouter request is required.
"""

import json
from unittest.mock import patch

import pytest


# ---------------------------------------------------------------------------
# 10.1  POST /generate — valid payload returns HTTP 200
# ---------------------------------------------------------------------------

def test_generate_valid_payload_returns_200(client):
    """
    Mock ai_engine.generate_code to return "mocked output".
    POST { "problem": "test", "language": "python" }.
    Assert HTTP 200 and output == "mocked output".

    Validates: Requirements 2.5, 8.4
    """
    with patch("ai_engine.generate_code", return_value="mocked output"):
        response = client.post(
            "/generate",
            data=json.dumps({"problem": "test", "language": "python"}),
            content_type="application/json",
        )

    assert response.status_code == 200
    data = response.get_json()
    assert data["output"] == "mocked output"


# ---------------------------------------------------------------------------
# 10.2  POST /explain — valid payload returns HTTP 200
# ---------------------------------------------------------------------------

def test_explain_valid_payload_returns_200(client):
    """
    Mock ai_engine.explain_code to return "mocked explanation".
    POST { "code": "x = 1", "language": "python" }.
    Assert HTTP 200 and output == "mocked explanation".

    Validates: Requirements 3.5, 8.4
    """
    with patch("ai_engine.explain_code", return_value="mocked explanation"):
        response = client.post(
            "/explain",
            data=json.dumps({"code": "x = 1", "language": "python"}),
            content_type="application/json",
        )

    assert response.status_code == 200
    data = response.get_json()
    assert data["output"] == "mocked explanation"


# ---------------------------------------------------------------------------
# 10.3  POST /generate — ConnectionError from AI engine returns HTTP 503
# ---------------------------------------------------------------------------

def test_generate_connection_error_returns_503(client):
    """
    Mock ai_engine.generate_code to raise ConnectionError("OpenRouter unreachable").
    Assert HTTP 503 with an `error` field in the response body.

    Validates: Requirements 7.3
    """
    with patch("ai_engine.generate_code", side_effect=ConnectionError("OpenRouter unreachable")):
        response = client.post(
            "/generate",
            data=json.dumps({"problem": "test", "language": "python"}),
            content_type="application/json",
        )

    assert response.status_code == 503
    data = response.get_json()
    assert "error" in data


# ---------------------------------------------------------------------------
# 10.4  POST /explain — TimeoutError from AI engine returns HTTP 503
# ---------------------------------------------------------------------------

def test_explain_timeout_error_returns_503(client):
    """
    Mock ai_engine.explain_code to raise TimeoutError("Timeout").
    Assert HTTP 503 with an `error` field in the response body.

    Validates: Requirements 7.3
    """
    with patch("ai_engine.explain_code", side_effect=TimeoutError("Timeout")):
        response = client.post(
            "/explain",
            data=json.dumps({"code": "x = 1", "language": "python"}),
            content_type="application/json",
        )

    assert response.status_code == 503
    data = response.get_json()
    assert "error" in data


# ---------------------------------------------------------------------------
# 10.5  CORS headers — response includes Access-Control-Allow-Origin
# ---------------------------------------------------------------------------

def test_cors_header_present_on_generate(client):
    """
    Send a cross-origin POST to /generate with an Origin header.
    Assert the response includes the Access-Control-Allow-Origin header.

    Validates: Requirements 8.3
    """
    with patch("ai_engine.generate_code", return_value="mocked output"):
        response = client.post(
            "/generate",
            data=json.dumps({"problem": "test", "language": "python"}),
            content_type="application/json",
            headers={"Origin": "http://example.com"},
        )

    assert "Access-Control-Allow-Origin" in response.headers
