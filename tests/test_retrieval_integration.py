import os
from pathlib import Path

import pytest


@pytest.mark.skipif(
    os.getenv("RUN_MODEL_TESTS") != "1",
    reason="Requires a real embedding model and ChromaDB",
)
def test_retrieval_preserves_late_document_facts(tmp_path, monkeypatch):
    from app.core.config import settings
    from app.ingestion.pipeline import IngestionPipeline

    db_path = tmp_path / "vector_db"

    monkeypatch.setattr(
        settings,
        "VECTOR_DB_PATH",
        str(db_path),
    )

    assert Path(settings.VECTOR_DB_PATH).resolve() == db_path.resolve()

    background = ("Aircraft engines require regular maintenance and inspection. ") * 40

    documents = {
        "engine_a.txt": (background + "The engine failure was caused by overheating."),
        "engine_b.txt": (background + "The engine failure was caused by oil leakage."),
    }

    pipeline = IngestionPipeline()

    db = pipeline.vectordb

    assert db.collection.count() == 0

    for filename, content in documents.items():
        path = tmp_path / filename

        path.write_text(content, encoding="utf-8")

        pipeline.ingest_document(str(path))

    count = db.collection.count()

    print("\n--- INGESTION RESULTS ---")
    print("Stored chunks:", count)

    assert count >= 4

    questions = [
        (
            "Which document mentions engine overheating?",
            "engine_a.txt",
            "overheating",
        ),
        (
            "Which document mentions oil leakage?",
            "engine_b.txt",
            "oil leakage",
        ),
    ]

    for question, expected_source, expected_fact in questions:
        results = db.similarity_search(
            query=question,
            top_k=count,
        )

        texts = results["documents"][0]
        metadata = results["metadatas"][0]
        distances = results["distances"][0]

        print("\n" + "=" * 60)
        print("Question:", question)
        print("Expected source:", expected_source)

        for rank, (text, meta, distance) in enumerate(
            zip(texts, metadata, distances),
            start=1,
        ):
            print(
                f"Rank {rank} | "
                f"Source: {meta['source']} | "
                f"Chunk: {meta['chunk_id']} | "
                f"Distance: {distance:.6f}"
            )

        best_source = metadata[0]["source"]
        best_text = texts[0].lower()

        print("Retrieved source:", best_source)
        print("Expected fact found:", expected_fact in best_text)

        assert best_source == expected_source
        assert expected_fact in best_text
        assert distances[1] - distances[0] > 1e-6

    print("\nReal retrieval integration test passed.")
