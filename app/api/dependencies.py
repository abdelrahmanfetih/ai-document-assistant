from collections.abc import Callable
from functools import lru_cache
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.services.rag_service import RAGService


@lru_cache(maxsize=1)
def get_rag_service() -> "RAGService":
    """Create and reuse the RAG service on demand."""
    from app.services.rag_service import RAGService

    return RAGService()


def run_query(query: str) -> str:
    """Execute a query using the cached RAG service."""
    return get_rag_service().query(query)


def get_query_handler() -> Callable[[str], str]:
    """Provide the query handler without loading the model."""
    return run_query
