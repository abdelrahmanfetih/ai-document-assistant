from fastapi import APIRouter, HTTPException
from app.services.rag_service import RAGService
from app.models.request_models import QueryRequest
from app.models.response_models import QueryResponse
from app.core.logging import logger

router = APIRouter()

rag_service = RAGService()

@router.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    try:
        logger.info(f"API query: {request.query}")
        answer = rag_service.query(request.query)
        return QueryResponse(answer=answer)
    except Exception as e:
        logger.error(f"Query failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))