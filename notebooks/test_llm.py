from app.services.rag_service import RAGService

query = "What is artificial intelligence?"

rag_service = RAGService()

answer = rag_service.query(query)

print("\nANSWER:\n")
print(answer)