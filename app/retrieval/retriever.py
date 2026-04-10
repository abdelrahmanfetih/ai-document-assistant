from typing import List, Dict

from app.vectorstore.vectordb import VectorDB
from app.core.config import settings
from app.core.logging import logger


class Retriever:

    def __init__(self):

        logger.info("Initializing retriever")

        self.vectordb = VectorDB()
        self.top_k = settings.TOP_K

    def retrieve(self, query: str) -> List[Dict]:

        logger.info(f"Retrieving documents for query: {query}")

        results = self.vectordb.similarity_search(
            query,
            top_k=self.top_k
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        retrieved_chunks = []

        for doc, meta in zip(documents, metadatas):

            retrieved_chunks.append({
                "text": doc,
                "metadata": meta
            })

        logger.info(f"Retrieved {len(retrieved_chunks)} chunks")

        return retrieved_chunks