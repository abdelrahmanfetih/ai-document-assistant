from functools import lru_cache
from typing import TYPE_CHECKING

from app.core.logging import logger

if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer


@lru_cache(maxsize=1)
def _get_embedding_model() -> "SentenceTransformer":
    from sentence_transformers import SentenceTransformer

    from app.core.config import settings

    return SentenceTransformer(settings.EMBEDDING_MODEL)


def split_text(
    text: str,
    chunk_size: int,
    chunk_overlap: int,
    *,
    model: "SentenceTransformer | None" = None,
) -> list[str]:
    """Split original text within the embedding model's token capacity."""

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if chunk_overlap < 0:
        raise ValueError("chunk_overlap cannot be negative")

    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    if not text.strip():
        return []

    if model is None:
        model = _get_embedding_model()

    tokenizer = model.tokenizer

    special_tokens = tokenizer.num_special_tokens_to_add(pair=False)
    capacity = model.max_seq_length - special_tokens

    if capacity <= 0:
        raise ValueError("Invalid embedding model token capacity")

    effective_size = min(chunk_size, capacity)

    if chunk_overlap >= effective_size:
        raise ValueError("chunk_overlap must be smaller than the effective chunk size")

    encoded = tokenizer(
        text,
        add_special_tokens=False,
        truncation=False,
        return_offsets_mapping=True,
        verbose=False,
    )

    offsets = encoded["offset_mapping"]

    if not offsets:
        return []

    chunks = []
    start = 0

    while start < len(offsets):
        end = min(start + effective_size, len(offsets))

        char_start = 0 if start == 0 else offsets[start][0]

        while end > start:
            char_end = len(text) if end == len(offsets) else offsets[end][0]

            chunk = text[char_start:char_end]

            token_ids = tokenizer.encode(
                chunk,
                add_special_tokens=False,
                truncation=False,
                verbose=False,
            )

            if len(token_ids) <= effective_size and chunk.strip():
                break

            end -= 1

        if end <= start:
            raise ValueError("Unable to create a valid chunk")

        chunks.append(chunk)

        if end == len(offsets):
            break

        next_start = end - chunk_overlap

        if next_start <= start:
            raise ValueError("Chunking cannot advance with this overlap")

        start = next_start

    return chunks


def chunk_documents(
    documents: list[dict],
    *,
    model: "SentenceTransformer | None" = None,
) -> list[dict]:
    """Chunk documents while preserving their metadata."""

    from app.core.config import settings

    logger.info("Starting tokenizer-aware document chunking")

    chunked_docs = []

    for doc in documents:
        chunks = split_text(
            doc["text"],
            settings.CHUNK_SIZE,
            settings.CHUNK_OVERLAP,
            model=model,
        )

        for chunk in chunks:
            chunked_docs.append(
                {
                    "text": chunk,
                    "metadata": {
                        **doc["metadata"],
                        "chunk_id": len(chunked_docs),
                    },
                }
            )

    logger.info(f"Created {len(chunked_docs)} chunks")

    return chunked_docs
