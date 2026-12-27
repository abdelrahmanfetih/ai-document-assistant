from app.core.logging import logger
from app.ingestion.chunking import chunk_documents
from app.ingestion.loaders import load_document
from app.ingestion.metadata import enrich_metadata
from app.vectorstore.vectordb import VectorDB


class IngestionPipeline:
    def __init__(self):

        logger.info("Initializing ingestion pipeline")

        self.vectordb = VectorDB()

    def ingest_document(self, file_path: str):

        logger.info(f"Starting ingestion for {file_path}")

        # Step 1: Load document
        docs = load_document(file_path)

        # Step 2: Chunk document
        chunks = chunk_documents(
            docs,
            model=self.vectordb.embedding_model,
        )

        # Step 3: Enrich metadata
        enriched_chunks = enrich_metadata(chunks)

        # Step 4: Store in vector DB
        self.vectordb.add_documents(enriched_chunks)

        logger.info("Ingestion completed successfully")
