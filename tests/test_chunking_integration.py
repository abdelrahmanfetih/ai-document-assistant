import os

import pytest


@pytest.mark.skipif(
    os.getenv("RUN_MODEL_TESTS") != "1",
    reason="Requires a real embedding model",
)
def test_chunks_fit_embedding_model():
    from sentence_transformers import SentenceTransformer

    from app.core.config import settings
    from app.ingestion.chunking import split_text

    model = SentenceTransformer(
        settings.EMBEDDING_MODEL,
        device="cpu",
    )

    tokenizer = model.tokenizer

    special_tokens = tokenizer.num_special_tokens_to_add(
        pair=False,
    )

    capacity = model.max_seq_length - special_tokens

    document = (
        "Predictive maintenance uses machine learning to estimate "
        "the remaining useful life of aircraft engines. "
    ) * 100

    chunks = split_text(
        document,
        settings.CHUNK_SIZE,
        settings.CHUNK_OVERLAP,
    )

    assert chunks, "No chunks were generated"

    oversized_chunks = []

    for index, chunk in enumerate(chunks):
        token_ids = tokenizer.encode(
            chunk,
            add_special_tokens=False,
            truncation=False,
        )

        token_count = len(token_ids)

        if token_count > capacity:
            oversized_chunks.append(
                {
                    "chunk_id": index,
                    "tokens": token_count,
                    "capacity": capacity,
                    "excess": token_count - capacity,
                }
            )

    assert not oversized_chunks, f"Chunks exceed embedding model capacity: {oversized_chunks}"
