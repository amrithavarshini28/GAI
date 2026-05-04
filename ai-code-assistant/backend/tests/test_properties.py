"""
test_properties.py
------------------
Property-based tests for the AI Code Assistant backend using Hypothesis.

Covers:
  5.1  Property 1 — prompts contain input text and language
       Validates: Requirements 2.4, 2.6, 3.4, 3.6

  5.2  Property 2 — backend returns HTTP 200 with output for valid input
       Validates: Requirements 2.5, 3.5, 8.4

  5.3  Property 3 — whitespace-only inputs are rejected
       Validates: Requirements 4.3, 4.4

  5.4  Property 4 — unsupported language values are rejected
       Validates: Requirements 4.5, 8.5

  5.5  Property 5 — supported language values are accepted and normalised
       Validates: Requirements 4.5, 8.1, 8.2

  5.6  Property 6 — OpenRouter message content is extracted correctly
       Validates: Requirements 7.2
"""

from unittest.mock import patch, MagicMock

import pytest
from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from ai_engine import (
    _build_generate_prompt,
    _build_explain_prompt,
    _call_openrouter,
)
from app import _validate_language, SUPPORTED_LANGUAGES


# ---------------------------------------------------------------------------
# 5.1  Property 1 — prompts contain input text and language
# Validates: Requirements 2.4, 2.6, 3.4, 3.6
# ---------------------------------------------------------------------------

@given(
    st.text(min_size=1),
    st.sampled_from(list(SUPPORTED_LANGUAGES)),
)
def test_property_1_generate_prompt_contains_input_and_language(problem, lang):
    """
    **Property 1: Prompts contain the input text and language**

    For any non-empty problem string and any supported language,
    _build_generate_prompt must contain both the problem text and the language name.

    **Validates: Requirements 2.4, 2.6**
    """
    prompt = _build_generate_prompt(problem, lang)
    assert problem in prompt, (
        f"Problem text not found in generate prompt.\n"
        f"Problem: {problem!r}\nLanguage: {lang!r}"
    )
    assert lang in prompt, (
        f"Language name not found in generate prompt.\n"
        f"Problem: {problem!r}\nLanguage: {lang!r}"
    )


@given(
    st.text(min_size=1),
    st.sampled_from(list(SUPPORTED_LANGUAGES)),
)
def test_property_1_explain_prompt_contains_input_and_language(code, lang):
    """
    **Property 1: Prompts contain the input text and language**

    For any non-empty code string and any supported language,
    _build_explain_prompt must contain both the code text and the language name.

    **Validates: Requirements 3.4, 3.6**
    """
    prompt = _build_explain_prompt(code, lang)
    assert code in prompt, (
        f"Code text not found in explain prompt.\n"
        f"Code: {code!r}\nLanguage: {lang!r}"
    )
    assert lang in prompt, (
        f"Language name not found in explain prompt.\n"
        f"Code: {code!r}\nLanguage: {lang!r}"
    )


# ---------------------------------------------------------------------------
# 5.2  Property 2 — backend returns HTTP 200 with output for valid input
# Validates: Requirements 2.5, 3.5, 8.4
# ---------------------------------------------------------------------------

@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(
    st.text(min_size=1).filter(lambda s: s.strip() != ""),
    st.text(min_size=1),
    st.sampled_from(list(SUPPORTED_LANGUAGES)),
)
def test_property_2_generate_returns_200_with_output(client, problem, output_text, lang):
    """
    **Property 2: Backend returns HTTP 200 with an `output` field for any valid input**

    For any non-empty, non-whitespace-only problem string and any supported language,
    POST /generate with a mocked AI engine must return HTTP 200
    and a JSON body whose `output` field equals the mock return value.

    **Validates: Requirements 2.5, 8.4**
    """
    with patch("app.ai_engine.generate_code", return_value=output_text):
        resp = client.post(
            "/generate",
            json={"problem": problem, "language": lang},
        )
    assert resp.status_code == 200, (
        f"Expected HTTP 200, got {resp.status_code}.\n"
        f"Problem: {problem!r}, Language: {lang!r}"
    )
    data = resp.get_json()
    assert "output" in data, f"Response JSON missing 'output' field: {data}"
    assert data["output"] == output_text, (
        f"Expected output {output_text!r}, got {data['output']!r}"
    )


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(
    st.text(min_size=1).filter(lambda s: s.strip() != ""),
    st.text(min_size=1),
    st.sampled_from(list(SUPPORTED_LANGUAGES)),
)
def test_property_2_explain_returns_200_with_output(client, code, output_text, lang):
    """
    **Property 2: Backend returns HTTP 200 with an `output` field for any valid input**

    For any non-empty, non-whitespace-only code string and any supported language,
    POST /explain with a mocked AI engine must return HTTP 200
    and a JSON body whose `output` field equals the mock return value.

    **Validates: Requirements 3.5, 8.4**
    """
    with patch("app.ai_engine.explain_code", return_value=output_text):
        resp = client.post(
            "/explain",
            json={"code": code, "language": lang},
        )
    assert resp.status_code == 200, (
        f"Expected HTTP 200, got {resp.status_code}.\n"
        f"Code: {code!r}, Language: {lang!r}"
    )
    data = resp.get_json()
    assert "output" in data, f"Response JSON missing 'output' field: {data}"
    assert data["output"] == output_text, (
        f"Expected output {output_text!r}, got {data['output']!r}"
    )


# ---------------------------------------------------------------------------
# 5.3  Property 3 — whitespace-only inputs are rejected
# Validates: Requirements 4.3, 4.4
# ---------------------------------------------------------------------------

@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(
    st.text(
        alphabet=st.characters(whitelist_categories=("Zs", "Cc")),
        min_size=0,
    ).filter(lambda s: s.strip() == "")
)
def test_property_3_whitespace_problem_rejected(client, whitespace_input):
    """
    **Property 3: Whitespace-only inputs are rejected by the backend**

    For any string that is empty or composed entirely of characters that
    Python's str.strip() removes (whitespace/control characters), POST /generate
    with that string as `problem` must return HTTP 400 with a JSON body
    containing an `error` field.

    **Validates: Requirements 4.3**
    """
    resp = client.post(
        "/generate",
        json={"problem": whitespace_input, "language": "python"},
    )
    assert resp.status_code == 400, (
        f"Expected HTTP 400 for whitespace problem {whitespace_input!r}, "
        f"got {resp.status_code}"
    )
    data = resp.get_json()
    assert "error" in data and data["error"], (
        f"Expected non-empty 'error' field in response: {data}"
    )


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(
    st.text(
        alphabet=st.characters(whitelist_categories=("Zs", "Cc")),
        min_size=0,
    ).filter(lambda s: s.strip() == "")
)
def test_property_3_whitespace_code_rejected(client, whitespace_input):
    """
    **Property 3: Whitespace-only inputs are rejected by the backend**

    For any string that is empty or composed entirely of characters that
    Python's str.strip() removes (whitespace/control characters), POST /explain
    with that string as `code` must return HTTP 400 with a JSON body
    containing an `error` field.

    **Validates: Requirements 4.4**
    """
    resp = client.post(
        "/explain",
        json={"code": whitespace_input, "language": "python"},
    )
    assert resp.status_code == 400, (
        f"Expected HTTP 400 for whitespace code {whitespace_input!r}, "
        f"got {resp.status_code}"
    )
    data = resp.get_json()
    assert "error" in data and data["error"], (
        f"Expected non-empty 'error' field in response: {data}"
    )


# ---------------------------------------------------------------------------
# 5.4  Property 4 — unsupported language values are rejected
# Validates: Requirements 4.5, 8.5
# ---------------------------------------------------------------------------

@given(
    st.text().filter(
        lambda s: s.strip().lower() not in SUPPORTED_LANGUAGES
    )
)
def test_property_4_unsupported_language_rejected(lang):
    """
    **Property 4: Unsupported language values are rejected**

    For any string that is not a case-insensitive member of SUPPORTED_LANGUAGES,
    _validate_language must return (None, <non-None error message>).

    **Validates: Requirements 4.5, 8.5**
    """
    result_lang, error = _validate_language(lang)
    assert result_lang is None, (
        f"Expected None for unsupported language {lang!r}, got {result_lang!r}"
    )
    assert error is not None, (
        f"Expected a non-None error message for unsupported language {lang!r}"
    )
    assert len(error) > 0, (
        f"Expected a non-empty error message for unsupported language {lang!r}"
    )


# ---------------------------------------------------------------------------
# 5.5  Property 5 — supported language values are accepted and normalised
# Validates: Requirements 4.5, 8.1, 8.2
# ---------------------------------------------------------------------------

def _random_case_variant(s: str) -> st.SearchStrategy:
    """Build a strategy that generates random-cased variants of string s."""
    char_strategies = [
        st.sampled_from([c.upper(), c.lower()]) if c.upper() != c.lower() else st.just(c)
        for c in s
    ]
    if not char_strategies:
        return st.just(s)
    return st.tuples(*char_strategies).map(lambda chars: "".join(chars))


@given(
    st.sampled_from(list(SUPPORTED_LANGUAGES)).flatmap(_random_case_variant)
)
def test_property_5_supported_language_accepted_and_normalised(variant):
    """
    **Property 5: All supported language values are accepted and normalised**

    For any string that is a case-insensitive match for a member of
    SUPPORTED_LANGUAGES (e.g. "Python", "PYTHON", "python"),
    _validate_language must return (variant.lower(), None).

    **Validates: Requirements 4.5, 8.1, 8.2**
    """
    result_lang, error = _validate_language(variant)
    assert error is None, (
        f"Expected no error for supported language variant {variant!r}, got: {error}"
    )
    assert result_lang == variant.lower(), (
        f"Expected normalised language {variant.lower()!r}, got {result_lang!r}"
    )


# ---------------------------------------------------------------------------
# 5.6  Property 6 — OpenRouter message content is extracted correctly
# Validates: Requirements 7.2
# ---------------------------------------------------------------------------

@given(st.text(min_size=1))
def test_property_6_openrouter_message_content_extracted(generated_string):
    """
    **Property 6: OpenRouter message content is extracted correctly**

    For any non-empty string returned in the assistant message content field of
    the OpenRouter JSON payload, _call_openrouter must return that exact string stripped of
    leading/trailing whitespace.

    **Validates: Requirements 7.2**
    """
    mock_response = MagicMock()
    mock_response.ok = True
    mock_response.json.return_value = {
        "choices": [{"message": {"content": generated_string}}],
    }
    mock_response.status_code = 200

    with patch("ai_engine.OPENROUTER_API_KEY", "test-key"), patch(
        "ai_engine.requests.post", return_value=mock_response
    ):
        result = _call_openrouter("any prompt")

    assert result == generated_string.strip(), (
        f"Expected {generated_string.strip()!r}, got {result!r}"
    )
