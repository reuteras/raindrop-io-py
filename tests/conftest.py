"""Provide shared test fixtures across *all* test suites."""

import os

import dotenv
import pytest

from raindropiopy import API

dotenv.load_dotenv()


@pytest.fixture
def api():
    """Fixture to return an API instance.

    The tests replay VCR cassettes, which have the Authorization header filtered out, so no real
    token is needed. Set RAINDROP_TOKEN only to record new cassettes.
    """
    yield API(os.environ.get("RAINDROP_TOKEN", "dummy"))
