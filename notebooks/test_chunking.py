from app.ingestion.loaders import load_document
from app.ingestion.chunking import chunk_documents

# Load the sample PDF
docs = load_document("data/raw/sample.pdf")

print(f"Loaded {len(docs)} documents")

# Chunk the documents
chunked = chunk_documents(docs)

print(f"Created {len(chunked)} chunks")

# Show first chunk
if chunked:
    print("\nFirst chunk:")
    print(chunked[0])