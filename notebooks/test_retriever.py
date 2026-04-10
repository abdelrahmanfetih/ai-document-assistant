from app.retrieval.retriever import Retriever

# Initialize retriever
retriever = Retriever()

# Test retrieval
query = "What is tokenization?"
results = retriever.retrieve(query)

print(f"Query: {query}")
print(f"Retrieved {len(results)} chunks")

for i, chunk in enumerate(results[:3]):  # Show first 3
    print(f"\nChunk {i+1}:")
    print(f"Text: {chunk['text'][:100]}...")
    print(f"Metadata: {chunk['metadata']}")