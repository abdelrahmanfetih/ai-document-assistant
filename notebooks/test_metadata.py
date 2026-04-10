from app.ingestion.loaders import load_document
from app.ingestion.chunking import chunk_documents
from app.ingestion.metadata import enrich_metadata

# Load and process
docs = load_document("data/raw/sample.pdf")
chunked = chunk_documents(docs)
enriched = enrich_metadata(chunked)

print(f"Enriched {len(enriched)} chunks")

# Show first enriched chunk
if enriched:
    print("\nFirst enriched chunk metadata:")
    print(enriched[0]["metadata"])