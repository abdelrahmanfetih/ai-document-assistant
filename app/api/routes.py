from collections.abc import Callable
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_query_handler
from app.core.logging import logger
from app.models.request_models import QueryRequest
from app.models.response_models import QueryResponse

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query_documents(
    request: QueryRequest,
    handler: Annotated[
        Callable[[str], str],
        Depends(get_query_handler),
    ],
) -> QueryResponse:
    try:
        logger.info("Processing document query")

        answer = handler(request.query)

        return QueryResponse(answer=answer)

    except Exception as error:
        logger.exception("Document query failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the document query.",
        ) from error
