import shutil
from pathlib import Path

from app.core.config import settings
from app.core.logging import logger
from app.ingestion.pipeline import IngestionPipeline


def rebuild_index():
    logger.info("Rebuilding vector index")

    # Clear vector DB
    db_path = Path(settings.VECTOR_DB_PATH)
    if db_path.exists():
        shutil.rmtree(db_path)
        logger.info("Cleared existing vector DB")

    # Re-ingest all documents
    data_folder = Path("data/raw")
    pipeline = IngestionPipeline()

    for file in data_folder.iterdir():
        if file.is_file():
            logger.info(f"Re-ingesting {file}")
            pipeline.ingest_document(str(file))

    logger.info("Index rebuild complete")


if __name__ == "__main__":
    rebuild_index()
