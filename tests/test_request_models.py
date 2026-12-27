import pytest
from pydantic import ValidationError

from app.models.request_models import QueryRequest


def test_valid_query():
    request = QueryRequest(query="What is machine learning?")

    assert request.query == "What is machine learning?"


def test_valid_arabic_query():
    request = QueryRequest(query="ما هو الذكاء الاصطناعي؟")

    assert request.query == "ما هو الذكاء الاصطناعي؟"


@pytest.mark.parametrize(
    "invalid_query",
    [
        "",
        "   ",
        "\t\n",
    ],
)
def test_reject_blank_queries(invalid_query):
    with pytest.raises(ValidationError):
        QueryRequest(query=invalid_query)


def test_reject_missing_query():
    with pytest.raises(ValidationError):
        QueryRequest()


def test_reject_null_query():
    with pytest.raises(ValidationError):
        QueryRequest(query=None)
