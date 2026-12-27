import sys
from types import ModuleType
from unittest.mock import Mock

import pytest

from app.api.dependencies import (
    get_query_handler,
    get_rag_service,
    run_query,
)


@pytest.fixture
def mock_rag_class(monkeypatch):
    get_rag_service.cache_clear()

    fake_module = ModuleType("app.services.rag_service")
    fake_class = Mock()
    fake_module.RAGService = fake_class

    monkeypatch.setitem(
        sys.modules,
        "app.services.rag_service",
        fake_module,
    )

    yield fake_class

    get_rag_service.cache_clear()


def test_service_is_created_once(mock_rag_class):
    service_1 = get_rag_service()
    service_2 = get_rag_service()

    assert service_1 is service_2

    mock_rag_class.assert_called_once()


def test_cache_statistics(mock_rag_class):
    get_rag_service()
    get_rag_service()
    get_rag_service()

    cache = get_rag_service.cache_info()

    assert cache.hits == 2
    assert cache.misses == 1
    assert cache.currsize == 1


def test_handler_does_not_initialize_service(mock_rag_class):
    handler = get_query_handler()

    assert callable(handler)

    mock_rag_class.assert_not_called()


def test_run_query_uses_service(mock_rag_class):
    service = mock_rag_class.return_value
    service.query.return_value = "Test answer"

    answer = run_query("What is RAG?")

    assert answer == "Test answer"

    service.query.assert_called_once_with("What is RAG?")
