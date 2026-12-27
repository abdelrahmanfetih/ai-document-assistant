from pathlib import Path

from app.core.logging import logger
from app.ingestion.pipeline import IngestionPipeline

data_folder = Path("data/raw")

pipeline = IngestionPipeline()

for file in data_folder.iterdir():
    if file.is_file():
        logger.info(f"Ingesting {file}")

        pipeline.ingest_document(str(file))
