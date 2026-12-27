import uuid
from datetime import UTC, datetime

from app.core.logging import logger


def enrich_metadata(chunks: list[dict]) -> list[dict]:

    logger.info("Adding metadata to chunks")

    document_id = str(uuid.uuid4())
    ingestion_time = datetime.now(UTC).isoformat()

    enriched_chunks = []

    for chunk in chunks:
        metadata = chunk["metadata"]

        source = metadata.get("source", "")

        file_type = source.split(".")[-1] if "." in source else "unknown"

        new_metadata = {
            **metadata,
            "document_id": document_id,
            "file_type": file_type,
            "ingestion_time": ingestion_time,
        }

        enriched_chunks.append({"text": chunk["text"], "metadata": new_metadata})

    logger.info(f"Metadata enrichment complete for document {document_id}")

    return enriched_chunks
