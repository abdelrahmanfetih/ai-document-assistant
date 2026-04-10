from app.ingestion.pipeline import IngestionPipeline

# Initialize pipeline
pipeline = IngestionPipeline()

# Ingest the sample PDF
pipeline.ingest_document("data/raw/sample.pdf")

print("Ingestion pipeline test completed successfully!")