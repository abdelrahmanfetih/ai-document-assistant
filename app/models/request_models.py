from typing import Annotated

from pydantic import BaseModel, StringConstraints


class QueryRequest(BaseModel):
    query: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
        ),
    ]
