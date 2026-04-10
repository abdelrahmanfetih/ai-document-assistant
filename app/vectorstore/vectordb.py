from typing import List, Dict

import chromadb
from sentence_transformers import SentenceTransformer

from app.core.config import settings
from app.core.logging import logger


class VectorDB:

    def __init__(self):

        logger.info("Initializing Vector Database")

        self.client = chromadb.PersistentClient(
            path=settings.VECTOR_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name="rag_documents"
        )

        logger.info("Loading embedding model")

        self.embedding_model = SentenceTransformer(
            settings.EMBEDDING_MODEL
        )

    def add_documents(self, chunks: List[Dict]):

        logger.info(f"Adding {len(chunks)} chunks to vector DB")

        texts = [c["text"] for c in chunks]
        metadatas = [c["metadata"] for c in chunks]

        embeddings = self.embedding_model.encode(texts).tolist()

        ids = [
            f'{m["document_id"]}_{m["chunk_id"]}'
            for m in metadatas
        ]

        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )

        logger.info("Documents added to vector DB")

    def similarity_search(self, query: str, top_k: int):

        logger.info(f"Searching vector DB: {query}")

        query_embedding = self.embedding_model.encode([query]).tolist()

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )

        return results

    def delete_document(self, document_id: str):

        logger.info(f"Deleting document: {document_id}")

        self.collection.delete(
            where={"document_id": document_id}
        )