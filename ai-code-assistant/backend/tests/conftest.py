"""
conftest.py
-----------
Pytest fixtures for the AI Code Assistant backend test suite.
"""

import pytest

from app import app as flask_application


@pytest.fixture()
def flask_app():
    """Configure the Flask app for testing and yield it."""
    flask_application.config.update({"TESTING": True})
    yield flask_application


@pytest.fixture()
def client(flask_app):
    """Provide a Flask test client."""
    return flask_app.test_client()
