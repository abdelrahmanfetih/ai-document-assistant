from app.llm.prompt_templates import build_rag_prompt

# Test the prompt building
query = "What is tokenization?"
contexts = [
    "Tokenization is the process of breaking text into tokens.",
    "Tokens are the basic units for LLMs."
]

prompt = build_rag_prompt(query, contexts)

print("Generated RAG Prompt:")
print(prompt)