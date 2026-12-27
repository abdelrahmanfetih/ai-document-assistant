import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Embedding
    EMBEDDING_MODEL: str

    # Vector DB
    VECTOR_DB_PATH: str

    # Chunking
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    # Retrieval
    TOP_K: int

    # LLM
    LLM_MODEL: str
    LLM_PROVIDER: str

    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(__file__), "../../.env")
    )


settings = Settings()
