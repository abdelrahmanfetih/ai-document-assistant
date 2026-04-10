from app.ingestion.loaders import load_document
from app.ingestion.chunking import chunk_documents
from app.ingestion.metadata import enrich_metadata
from app.vectorstore.vectordb import VectorDB

# Process document
docs = load_document("data/raw/sample.pdf")
chunked = chunk_documents(docs)
enriched = enrich_metadata(chunked)

print(f"Processed {len(enriched)} chunks")

# Initialize Vector DB with test collection
import chromadb
import time
client = chromadb.PersistentClient(path="data/vector_db")
collection_name = f"test_rag_documents_{int(time.time())}"
collection = client.get_or_create_collection(name=collection_name)

# Manually add for testing
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

texts = [c["text"] for c in enriched]
metadatas = [c["metadata"] for c in enriched]
embeddings = model.encode(texts).tolist()
ids = [f'{m["document_id"]}_{m["chunk_id"]}' for m in metadatas]

print("IDs:", ids[:5])  # Print first 5

collection.add(documents=texts, embeddings=embeddings, metadatas=metadatas, ids=ids)

# Test search
query = "What is tokenization?"
query_embedding = model.encode([query]).tolist()
results = collection.query(query_embeddings=query_embedding, n_results=3)

print(f"\nSearch results for: '{query}'")
for i, doc in enumerate(results['documents'][0]):
    print(f"Result {i+1}: {doc[:100]}...")  # First 100 chars