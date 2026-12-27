from unittest.mock import patch

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient


@pytest.fixture
def api_client():
    with patch("app.services.rag_service.RAGService"):
        from app.api import routes

    with patch.object(routes, "rag_service") as mock_service:
        app = FastAPI()
        app.include_router(routes.router, prefix="/api/v1")

        with TestClient(app) as client:
            yield client, mock_service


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
    client, mock_service = api_client

    response = client.post(
        "/api/v1/query",
        json=payload,
    )

    assert response.status_code == 422
    mock_service.query.assert_not_called()


def test_valid_query_returns_200(api_client):
    client, mock_service = api_client

    mock_service.query.return_value = "The RUL cap is 125 cycles."

    response = client.post(
        "/api/v1/query",
        json={"query": "What is the RUL cap?"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "answer": "The RUL cap is 125 cycles."
    }

    mock_service.query.assert_called_once_with(
        "What is the RUL cap?"
    )


def test_query_is_normalized(api_client):
    client, mock_service = api_client

    mock_service.query.return_value = "Example answer"

    response = client.post(
        "/api/v1/query",
        json={"query": "   Explain RAG   "},
    )

    assert response.status_code == 200

    mock_service.query.assert_called_once_with("Explain RAG")
