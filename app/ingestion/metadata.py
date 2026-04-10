import uuid
from datetime import datetime
from typing import List, Dict

from app.core.logging import logger


def enrich_metadata(chunks: List[Dict]) -> List[Dict]:

    logger.info("Adding metadata to chunks")

    document_id = str(uuid.uuid4())
    ingestion_time = datetime.utcnow().isoformat()

    enriched_chunks = []

    for chunk in chunks:

        metadata = chunk["metadata"]

        source = metadata.get("source", "")

        file_type = source.split(".")[-1] if "." in source else "unknown"

        new_metadata = {
            **metadata,
            "document_id": document_id,
            "file_type": file_type,
            "ingestion_time": ingestion_time
        }

        enriched_chunks.append({
            "text": chunk["text"],
            "metadata": new_metadata
        })

    logger.info(f"Metadata enrichment complete for document {document_id}")

    return enriched_chunks