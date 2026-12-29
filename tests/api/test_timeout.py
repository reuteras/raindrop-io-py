"""Test that requests to the API can't wait forever."""

import socket

import pytest
from requests.exceptions import ReadTimeout

from raindropiopy import API
from raindropiopy.api import DEFAULT_TIMEOUT


def test_default_timeout() -> None:
    """There is a timeout unless it is turned off."""
    assert API("token").timeout == DEFAULT_TIMEOUT
    assert API("token", timeout=None).timeout is None


@pytest.mark.parametrize("method", ["get", "put", "post"])
def test_silent_server_times_out(method: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """A server that accepts the connection but never answers raises an error."""
    monkeypatch.setenv("OAUTHLIB_INSECURE_TRANSPORT", "1")
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    with socket.create_server(("127.0.0.1", 0)) as server:
        url = f"http://127.0.0.1:{server.getsockname()[1]}/"
        with API("token", timeout=0.2) as api, pytest.raises(ReadTimeout):
            getattr(api, method)(url)
