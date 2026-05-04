"""
app.py
------
Flask backend for the AI Code Assistant.
Exposes two endpoints:
  POST /generate  – generate code from a problem description
  POST /explain   – explain an existing code snippet

Run with:
  python app.py
"""

from flask import Flask, request, jsonify
from flask_cors import CORS

import ai_engine
from ai_engine import is_code_incomplete

app = Flask(__name__)

# Allow requests from any origin (wildcard *) so the frontend works from
# file://, http://127.0.0.1:5000, and http://localhost:5000 without extra config.
CORS(app)

SUPPORTED_LANGUAGES = {"html", "css", "java", "python", "javascript", "sql"}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _validate_language(language: str | None) -> tuple[str | None, str | None]:
    """
    Validate and normalise the language field.
    Returns (normalised_language, error_message).
    """
    if not language or not language.strip():
        return None, "The 'language' field is required and must not be empty."
    lang = language.strip().lower()
    if lang not in SUPPORTED_LANGUAGES:
        return None, (
            f"Unsupported language '{language}'. "
            f"Supported values: {', '.join(sorted(SUPPORTED_LANGUAGES))}."
        )
    return lang, None


def _error(message: str, status: int):
    """Return a JSON error response."""
    return jsonify({"error": message}), status


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.post("/generate")
def generate():
    """
    POST /generate
    Request body (JSON): { "problem": "...", "language": "..." }
    Response (JSON):     { "output": "..." }
    """
    data = request.get_json(silent=True) or {}

    problem: str = data.get("problem", "")
    if not problem or not problem.strip():
        return _error("The 'problem' field is required and must not be empty.", 400)

    language_raw: str = data.get("language", "")
    language, lang_error = _validate_language(language_raw)
    if lang_error:
        return _error(lang_error, 400)

    try:
        output = ai_engine.generate_code(problem.strip(), language)
        return jsonify({"output": output}), 200
    except ConnectionError as exc:
        return _error(str(exc), 503)
    except TimeoutError as exc:
        return _error(str(exc), 503)
    except RuntimeError as exc:
        return _error(str(exc), 502)
    except Exception as exc:  # noqa: BLE001
        app.logger.exception("Unexpected error in /generate")
        return _error(f"An unexpected error occurred: {exc}", 500)


@app.post("/explain")
def explain():
    """
    POST /explain
    Request body (JSON): { "code": "...", "language": "..." }
    Response (JSON):     { "output": "..." }
    """
    data = request.get_json(silent=True) or {}

    code: str = data.get("code", "")
    if not code or not code.strip():
        return _error("The 'code' field is required and must not be empty.", 400)

    language_raw: str = data.get("language", "")
    language, lang_error = _validate_language(language_raw)
    if lang_error:
        return _error(lang_error, 400)

    try:
        # Warn if code looks incomplete but still process it
        warning = ""
        if is_code_incomplete(code.strip()):
            warning = "⚠️ Note: This code may be incomplete (unbalanced brackets detected). The explanation is based on what was provided.\n\n"

        output = ai_engine.explain_code(code.strip(), language)
        return jsonify({"output": warning + output}), 200
    except ConnectionError as exc:
        return _error(str(exc), 503)
    except TimeoutError as exc:
        return _error(str(exc), 503)
    except RuntimeError as exc:
        return _error(str(exc), 502)
    except Exception as exc:  # noqa: BLE001
        app.logger.exception("Unexpected error in /explain")
        return _error(f"An unexpected error occurred: {exc}", 500)


@app.post("/concept")
def concept():
    """
    POST /concept
    Request body (JSON): { "topic": "...", "language": "..." }
    Response (JSON):     { "output": "..." }
    """
    data = request.get_json(silent=True) or {}

    topic: str = data.get("topic", "")
    if not topic or not topic.strip():
        return _error("Please enter a concept or topic to explain.", 400)

    language: str = data.get("language", "general").strip().lower()

    try:
        output = ai_engine.explain_concept(topic.strip(), language)
        return jsonify({"output": output}), 200
    except ConnectionError as exc:
        return _error(str(exc), 503)
    except TimeoutError as exc:
        return _error(str(exc), 503)
    except RuntimeError as exc:
        return _error(str(exc), 502)
    except Exception as exc:
        app.logger.exception("Unexpected error in /concept")
        return _error(f"An unexpected error occurred: {exc}", 500)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
