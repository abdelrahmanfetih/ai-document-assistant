import pytest

from app.ingestion.chunking import split_text


class CharacterTokenizer:
    """Treat every character as one token for predictable tests."""

    def num_special_tokens_to_add(self, pair=False):
        return 2

    def __call__(self, text, **kwargs):
        return {"offset_mapping": [(index, index + 1) for index in range(len(text))]}

    def encode(self, text, **kwargs):
        return list(range(len(text)))


class FakeEmbeddingModel:
    """Simulate a model with eight available content tokens."""

    max_seq_length = 10
    tokenizer = CharacterTokenizer()


@pytest.fixture
def model():
    return FakeEmbeddingModel()


@pytest.mark.parametrize(
    "size, overlap",
    [
        (0, 0),
        (-1, 0),
        (10, -1),
        (10, 10),
        (10, 11),
        (20, 8),
        (20, 9),
    ],
)
def test_invalid_chunk_configuration(model, size, overlap):
    with pytest.raises(ValueError):
        split_text(
            "ABCDEFGHIJKLMNO",
            size,
            overlap,
            model=model,
        )


@pytest.mark.parametrize("text", ["", "   ", "\t\n"])
def test_empty_or_blank_text(model, text):
    assert split_text(text, 8, 2, model=model) == []


def test_text_exactly_at_capacity(model):
    chunks = split_text("ABCDEFGH", 20, 2, model=model)

    assert chunks == ["ABCDEFGH"]


def test_text_one_token_over_capacity(model):
    chunks = split_text("ABCDEFGHI", 20, 0, model=model)

    assert chunks == ["ABCDEFGH", "I"]


def test_overlap_is_preserved(model):
    chunks = split_text("ABCDEFGHIJKL", 8, 2, model=model)

    assert chunks == ["ABCDEFGH", "GHIJKL"]


def test_zero_overlap_reconstruction(model):
    text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    chunks = split_text(text, 8, 0, model=model)

    assert "".join(chunks) == text


def test_configured_size_below_model_capacity(model):
    chunks = split_text("ABCDEFGHIJ", 4, 0, model=model)

    assert chunks == ["ABCD", "EFGH", "IJ"]


def test_unicode_text_preservation(model):
    text = "الذكاء الاصطناعي — Künstliche Intelligenz"

    chunks = split_text(text, 8, 0, model=model)

    assert "".join(chunks) == text
