"""
test_validation.py
------------------
Unit tests for backend validation logic in app.py.

Covers:
  3.1  _validate_language — supported languages (all six, case-insensitive)
  3.2  _validate_language — unsupported and empty inputs
  3.3  /generate endpoint — HTTP 400 cases
  3.4  /explain endpoint — HTTP 400 cases
  3.5  Error mapping — 503 and 502 responses
"""

import pytest
from unittest.mock import patch

from app import _validate_language, SUPPORTED_LANGUAGES


# ---------------------------------------------------------------------------
# 3.1  _validate_language — supported languages (all six, case-insensitive)
# Requirements: 4.5, 8.1, 8.2
# ---------------------------------------------------------------------------

class TestValidateLanguageSupported:
    """All six supported languages are accepted and normalised to lowercase."""

    @pytest.mark.parametrize("lang", [
        # lowercase
        "html", "css", "java", "python", "javascript", "sql",
        # uppercase
        "HTML", "CSS", "JAVA", "PYTHON", "JAVASCRIPT", "SQL",
        # mixed case
        "Html", "Css", "Java", "Python", "JavaScript", "Sql",
        "hTmL", "jAvAsCrIpT",
    ])
    def test_supported_language_returns_lowercase_and_no_error(self, lang):
        result_lang, error = _validate_language(lang)
        assert error is None, f"Expected no error for '{lang}', got: {error}"
        assert result_lang == lang.lower(), (
            f"Expected '{lang.lower()}', got '{result_lang}'"
        )

    def test_all_six_languages_are_covered(self):
        """Sanity-check that SUPPORTED_LANGUAGES contains exactly the six expected values."""
        expected = {"html", "css", "java", "python", "javascript", "sql"}
        assert SUPPORTED_LANGUAGES == expected


# ---------------------------------------------------------------------------
# 3.2  _validate_language — unsupported and empty inputs
# Requirements: 4.5, 8.5
# ---------------------------------------------------------------------------

class TestValidateLanguageUnsupported:
    """Empty, whitespace-only, and arbitrary unsupported names are rejected."""

    @pytest.mark.parametrize("lang", [
        "",           # empty string
        " ",          # single space
        "   ",        # multiple spaces
        "\t",         # tab
        "\n",         # newline
        "  \t  ",     # mixed whitespace
    ])
    def test_empty_or_whitespace_returns_none_and_error(self, lang):
        result_lang, error = _validate_language(lang)
        assert result_lang is None, f"Expected None for '{repr(lang)}', got '{result_lang}'"
        assert error and len(error) > 0, f"Expected a non-empty error for '{repr(lang)}'"

    @pytest.mark.parametrize("lang", [
        "ruby",
        "go",
        "typescript",
        "c++",
        "rust",
        "kotlin",
        "swift",
        "php",
        "r",
        "bash",
        "RUBY",
        "TypeScript",
        "notAlanguage",
        "123",
    ])
    def test_unsupported_language_returns_none_and_error(self, lang):
        result_lang, error = _validate_language(lang)
        assert result_lang is None, f"Expected None for '{lang}', got '{result_lang}'"
        assert error and len(error) > 0, f"Expected a non-empty error for '{lang}'"

    def test_none_input_returns_none_and_error(self):
        result_lang, error = _validate_language(None)
        assert result_lang is None
        assert error and len(error) > 0


# ---------------------------------------------------------------------------
# 3.3  /generate endpoint — HTTP 400 cases
# Requirements: 4.3, 4.5
# ---------------------------------------------------------------------------

class TestGenerateEndpoint400:
    """POST /generate returns HTTP 400 with an 'error' field for invalid input."""

    def test_missing_problem_returns_400(self, client):
        resp = client.post("/generate", json={"language": "python"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_empty_problem_returns_400(self, client):
        resp = client.post("/generate", json={"problem": "", "language": "python"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_whitespace_only_problem_returns_400(self, client):
        resp = client.post("/generate", json={"problem": "   ", "language": "python"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_missing_language_returns_400(self, client):
        resp = client.post("/generate", json={"problem": "Write a hello world"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_unsupported_language_returns_400(self, client):
        resp = client.post(
            "/generate", json={"problem": "Write a hello world", "language": "ruby"}
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_empty_language_returns_400(self, client):
        resp = client.post(
            "/generate", json={"problem": "Write a hello world", "language": ""}
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_whitespace_only_language_returns_400(self, client):
        resp = client.post(
            "/generate", json={"problem": "Write a hello world", "language": "  "}
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]


# ---------------------------------------------------------------------------
# 3.4  /explain endpoint — HTTP 400 cases
# Requirements: 4.4, 4.5
# ---------------------------------------------------------------------------

class TestExplainEndpoint400:
    """POST /explain returns HTTP 400 with an 'error' field for invalid input."""

    def test_missing_code_returns_400(self, client):
        resp = client.post("/explain", json={"language": "python"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_empty_code_returns_400(self, client):
        resp = client.post("/explain", json={"code": "", "language": "python"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_whitespace_only_code_returns_400(self, client):
        resp = client.post("/explain", json={"code": "   ", "language": "python"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_missing_language_returns_400(self, client):
        resp = client.post("/explain", json={"code": "x = 1"})
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_unsupported_language_returns_400(self, client):
        resp = client.post(
            "/explain", json={"code": "x = 1", "language": "ruby"}
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_empty_language_returns_400(self, client):
        resp = client.post(
            "/explain", json={"code": "x = 1", "language": ""}
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]

    def test_whitespace_only_language_returns_400(self, client):
        resp = client.post(
            "/explain", json={"code": "x = 1", "language": "  "}
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data and data["error"]


# ---------------------------------------------------------------------------
# 3.5  Error mapping — 503 and 502 responses
# Requirements: 7.3, 7.4
# ---------------------------------------------------------------------------

class TestErrorMapping:
    """Backend maps AI engine exceptions to the correct HTTP status codes."""

    # /generate — ConnectionError → 503
    def test_generate_connection_error_returns_503(self, client):
        with patch("app.ai_engine.generate_code", side_effect=ConnectionError("OpenRouter unreachable")):
            resp = client.post(
                "/generate", json={"problem": "Write hello world", "language": "python"}
            )
        assert resp.status_code == 503
        data = resp.get_json()
        assert "error" in data and data["error"]

    # /generate — RuntimeError → 502
    def test_generate_runtime_error_returns_502(self, client):
        with patch("app.ai_engine.generate_code", side_effect=RuntimeError("OpenRouter error response")):
            resp = client.post(
                "/generate", json={"problem": "Write hello world", "language": "python"}
            )
        assert resp.status_code == 502
        data = resp.get_json()
        assert "error" in data and data["error"]

    # /explain — ConnectionError → 503
    def test_explain_connection_error_returns_503(self, client):
        with patch("app.ai_engine.explain_code", side_effect=ConnectionError("OpenRouter unreachable")):
            resp = client.post(
                "/explain", json={"code": "x = 1", "language": "python"}
            )
        assert resp.status_code == 503
        data = resp.get_json()
        assert "error" in data and data["error"]

    # /explain — RuntimeError → 502
    def test_explain_runtime_error_returns_502(self, client):
        with patch("app.ai_engine.explain_code", side_effect=RuntimeError("OpenRouter error response")):
            resp = client.post(
                "/explain", json={"code": "x = 1", "language": "python"}
            )
        assert resp.status_code == 502
        data = resp.get_json()
        assert "error" in data and data["error"]
