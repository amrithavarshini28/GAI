"""
test_ai_engine.py
-----------------
Unit tests for AI engine prompt builders in ai_engine.py.

Covers:
  4.1  _build_generate_prompt — contains problem text and language
  4.2  _build_generate_prompt — includes correct language hint
  4.3  _build_explain_prompt  — contains code text and language
"""

import pytest

from ai_engine import (
    _build_generate_prompt,
    _build_explain_prompt,
    _rule_based_generate,
    LANGUAGE_HINTS,
)

SUPPORTED_LANGUAGES = ["html", "css", "java", "python", "javascript", "sql"]


# ---------------------------------------------------------------------------
# 4.1  _build_generate_prompt — contains problem text and language
# Requirements: 2.4, 2.6
# ---------------------------------------------------------------------------

class TestBuildGeneratePromptContents:
    """_build_generate_prompt includes the problem text and language name."""

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_problem_text(self, language):
        problem = f"Write a hello world program for {language}"
        prompt = _build_generate_prompt(problem, language)
        assert problem in prompt, (
            f"Expected problem text to appear in prompt for language '{language}'"
        )

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_language_name(self, language):
        problem = "Print numbers from 1 to 10"
        prompt = _build_generate_prompt(problem, language)
        assert language in prompt, (
            f"Expected language name '{language}' to appear in prompt"
        )

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_both_problem_and_language(self, language):
        problem = "Create a login form"
        prompt = _build_generate_prompt(problem, language)
        assert problem in prompt, (
            f"Problem text missing from prompt for language '{language}'"
        )
        assert language in prompt, (
            f"Language name '{language}' missing from prompt"
        )


# ---------------------------------------------------------------------------
# 4.2  _build_generate_prompt — includes correct language hint
# Requirements: 2.7–2.12
# ---------------------------------------------------------------------------

class TestBuildGeneratePromptLanguageHints:
    """_build_generate_prompt includes the correct hint from LANGUAGE_HINTS."""

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_language_hint(self, language):
        problem = "Sort a list of numbers"
        prompt = _build_generate_prompt(problem, language)
        expected_hint = LANGUAGE_HINTS[language]
        assert expected_hint in prompt, (
            f"Expected hint for '{language}' to appear in prompt.\n"
            f"Hint: {expected_hint!r}\n"
            f"Prompt: {prompt!r}"
        )

    def test_html_hint_present(self):
        prompt = _build_generate_prompt("Build a nav bar", "html")
        assert LANGUAGE_HINTS["html"] in prompt

    def test_css_hint_present(self):
        prompt = _build_generate_prompt("Style a button", "css")
        assert LANGUAGE_HINTS["css"] in prompt

    def test_javascript_hint_present(self):
        prompt = _build_generate_prompt("Toggle a modal", "javascript")
        assert LANGUAGE_HINTS["javascript"] in prompt

    def test_python_hint_present(self):
        prompt = _build_generate_prompt("Read a CSV file", "python")
        assert LANGUAGE_HINTS["python"] in prompt

    def test_java_hint_present(self):
        prompt = _build_generate_prompt("Implement a stack", "java")
        assert LANGUAGE_HINTS["java"] in prompt

    def test_sql_hint_present(self):
        prompt = _build_generate_prompt("Select all users", "sql")
        assert LANGUAGE_HINTS["sql"] in prompt


# ---------------------------------------------------------------------------
# 4.3  _build_explain_prompt — contains code text and language
# Requirements: 3.4, 3.6
# ---------------------------------------------------------------------------

class TestBuildExplainPromptContents:
    """_build_explain_prompt includes the code text and language name."""

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_code_text(self, language):
        code = f"sample_{language}_code_snippet"
        prompt = _build_explain_prompt(code, language)
        assert code in prompt, (
            f"Expected code text to appear in prompt for language '{language}'"
        )

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_language_name(self, language):
        code = "x = 42"
        prompt = _build_explain_prompt(code, language)
        assert language in prompt, (
            f"Expected language name '{language}' to appear in prompt"
        )

    @pytest.mark.parametrize("language", SUPPORTED_LANGUAGES)
    def test_prompt_contains_both_code_and_language(self, language):
        code = "print('hello world')"
        prompt = _build_explain_prompt(code, language)
        assert code in prompt, (
            f"Code text missing from prompt for language '{language}'"
        )
        assert language in prompt, (
            f"Language name '{language}' missing from prompt"
        )


class TestRuleBasedGenerate:
    def test_python_calculator_prompt_matches_without_arithmetic_word(self):
        output = _rule_based_generate("simple calculator using switch case", "python")
        assert output is not None
        assert "match op" in output
