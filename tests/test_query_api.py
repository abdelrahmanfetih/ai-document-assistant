from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

from app.api.dependencies import get_query_handler
from app.main import app


@pytest.fixture
def api_client(monkeypatch):
    mock_handler = Mock()

    def override_handler():
        return mock_handler

    monkeypatch.setitem(
        app.dependency_overrides,
        get_query_handler,
        override_handler,
    )

    with TestClient(app) as client:
        yield client, mock_handler


@pytest.mark.parametrize(
    "payload",
    [
        {"query": ""},
        {"query": "   "},
        {"query": "\t\n"},
        {"query": None},
        {},
    ],
)
def test_invalid_query_returns_422(api_client, payload):
    client, mock_handler = api_client

    response = client.post(
        "/api/v1/query",
        json=payload,
    )

    assert response.status_code == 422
    mock_handler.assert_not_called()


def test_valid_query_returns_200(api_client):
    client, mock_handler = api_client

    mock_handler.return_value = "The RUL cap is 125 cycles."

    response = client.post(
        "/api/v1/query",
        json={"query": "What is the RUL cap?"},
    )

    assert response.status_code == 200
    assert response.json() == {"answer": "The RUL cap is 125 cycles."}

    mock_handler.assert_called_once_with("What is the RUL cap?")


def test_query_is_normalized(api_client):
    client, mock_handler = api_client

    mock_handler.return_value = "Example answer"

    response = client.post(
        "/api/v1/query",
        json={"query": "   Explain RAG   "},
    )

    assert response.status_code == 200
    mock_handler.assert_called_once_with("Explain RAG")


def test_internal_error_is_not_exposed(api_client):
    client, mock_handler = api_client

    mock_handler.side_effect = RuntimeError("Internal database connection failed")

    response = client.post(
        "/api/v1/query",
        json={"query": "What is AI?"},
    )

    assert response.status_code == 500

    assert response.json() == {"detail": "Unable to process the document query."}

    assert "Internal database" not in response.text
