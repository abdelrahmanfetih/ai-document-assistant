from app.core.logging import logger
from app.llm.llm_client import LLMClient
from app.llm.prompt_templates import build_rag_prompt
from app.retrieval.retriever import Retriever


class RAGService:
    def __init__(self):

        logger.info("Initializing RAG service")

        self.retriever = Retriever()
        self.llm_client = LLMClient()

    def query(self, user_query: str) -> str:

        logger.info(f"Processing query: {user_query}")

        # Retrieve relevant chunks
        retrieved_chunks = self.retriever.retrieve(user_query)

        # Extract text from chunks
        contexts = [chunk["text"] for chunk in retrieved_chunks]

        # Build RAG prompt
        prompt = build_rag_prompt(user_query, contexts)

        # Generate answer
        answer = self.llm_client.generate(prompt)

        logger.info("Query processed successfully")

        return answer
