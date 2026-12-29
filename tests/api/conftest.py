"""Provide all shared test fixtures for API tests."""

import os
from pathlib import Path

import pytest
from vcr import VCR

from raindropiopy import API

# Define once for "from tests.api.conftest import vcr" in every test where we touch Raindrop.
vcr = VCR(
    cassette_library_dir=str(Path(__file__).parent / Path("cassettes")),
    filter_headers=["Authorization"],
    path_transformer=VCR.ensure_suffix(".yaml"),
    # In CI, only replay: a missing cassette fails the test instead of turning into a live API call.
    record_mode="none" if os.environ.get("CI") else "once",
)


@pytest.fixture()
def mock_api():
    """Fixture for a "mock" API instance."""
    yield API("dummy")
