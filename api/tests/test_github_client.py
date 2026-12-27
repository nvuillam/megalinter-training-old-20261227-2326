"""Tests of the code host client."""

import pytest

requests = pytest.importorskip("requests")
github_client = pytest.importorskip("patchwork.github_client")


def test_api_key_is_read_from_the_environment(monkeypatch):
    """The key comes from PATCHWORK_API_KEY."""
    monkeypatch.setenv("PATCHWORK_API_KEY", "from-the-environment")
    assert github_client.api_key() == "from-the-environment"


def test_missing_api_key_is_reported(monkeypatch):
    """Without PATCHWORK_API_KEY the error says which variable to set."""
    monkeypatch.delenv("PATCHWORK_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="PATCHWORK_API_KEY"):
        github_client.api_key()


def test_request_sends_the_key(monkeypatch):
    """The key is sent as a bearer token."""
    seen = {}

    class Response:
        """A response with no pull requests."""

        @staticmethod
        def json():
            """Return an empty list."""
            return []

    def fake_get(url, headers, timeout):
        seen.update(url=url, headers=headers, timeout=timeout)
        return Response()

    monkeypatch.setenv("PATCHWORK_API_KEY", "k")
    monkeypatch.setattr(requests, "get", fake_get)
    assert github_client.open_pull_requests("octo/demo") == []
    assert seen["headers"] == {"Authorization": "Bearer k"}
