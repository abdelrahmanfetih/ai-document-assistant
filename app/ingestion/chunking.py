from typing import List, Dict
import tiktoken
from app.core.config import settings
from app.core.logging import logger


def split_text(text: str,
               chunk_size: int,
               chunk_overlap: int) -> List[str]:

    # Use tiktoken for token counting
    encoding = tiktoken.get_encoding("cl100k_base")  # GPT-3.5/4 encoding

    tokens = encoding.encode(text)
    chunks = []
    start = 0

    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)

        if end == len(tokens):
            break

        # Move start with overlap
        start = end - chunk_overlap

    return chunks


def chunk_documents(documents: List[Dict]) -> List[Dict]:

    logger.info("Starting document chunking")

    chunk_size = settings.CHUNK_SIZE
    chunk_overlap = settings.CHUNK_OVERLAP

    chunked_docs = []
    global_chunk_id = 0

    for doc in documents:

        text = doc["text"]
        metadata = doc["metadata"]

        chunks = split_text(text, chunk_size, chunk_overlap)

        for chunk in chunks:

            chunked_docs.append({
                "text": chunk,
                "metadata": {
                    **metadata,
                    "chunk_id": global_chunk_id
                }
            })
            global_chunk_id += 1

    logger.info(f"Created {len(chunked_docs)} chunks")

    return chunked_docs