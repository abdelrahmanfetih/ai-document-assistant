from typing import List


def build_rag_prompt(query: str, contexts: List[str]) -> str:

    context_text = "\n\n".join(contexts)

    prompt = f"""
You are a helpful AI assistant.

Use ONLY the context below to answer the question.

If the answer is not in the context, say:
"I could not find the answer in the provided documents."

Context:
{context_text}

Question:
{query}

Answer:
"""

    return prompt