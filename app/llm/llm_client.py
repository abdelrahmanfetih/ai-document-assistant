from app.core.config import settings
from app.core.logging import logger

import ollama


class LLMClient:

    def __init__(self):

        logger.info("Initializing LLM client")

        self.model = settings.LLM_MODEL

    def generate(self, prompt: str) -> str:

        logger.info("Sending prompt to LLM")

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]