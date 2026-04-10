# Manual Document RAG System

A **professional Retrieval-Augmented Generation (RAG)** project for querying manuals and business documents using a fully **manual pipeline** — built **without LangChain**.

This repository demonstrates how to design a modular RAG application from the ground up using **FastAPI**, **Streamlit**, **ChromaDB**, **Sentence Transformers**, and a local **Ollama** LLM. Every core stage is implemented explicitly: document loading, chunking, metadata enrichment, vector indexing, retrieval, prompt construction, and answer generation.

---

## 🚀 Key Highlights

- **No LangChain dependency** — the entire pipeline is implemented manually for clarity and control
- **Multi-format ingestion** — supports `TXT`, `PDF`, and `DOCX` files
- **Token-aware chunking** using `tiktoken`
- **Semantic retrieval** with embeddings and persistent vector storage
- **FastAPI backend** for production-style API access
- **Streamlit frontend** for interactive querying
- **Structured logging** for observability and debugging
- **Modular architecture** for easy extension and experimentation

---

## 🏗️ Architecture Overview

```mermaid
flowchart TD
    A[Raw Documents\nTXT / PDF / DOCX] --> B[Loaders]
    B --> C[Chunking]
    C --> D[Metadata Enrichment]
    D --> E[Embedding Generation]
    E --> F[Chroma Vector Store]

    G[User Query] --> H[Retriever]
    H --> F
    F --> I[Top-K Relevant Chunks]
    I --> J[Prompt Builder]
    J --> K[Ollama LLM]
    K --> L[Answer Returned via API / UI]
```

### Query Flow

1. A document is loaded from `data/raw/`
2. Content is split into chunks with overlap
3. Metadata is attached for traceability
4. Embeddings are generated and stored in ChromaDB
5. A user query is embedded and matched against stored chunks
6. Retrieved context is inserted into a custom RAG prompt
7. The LLM generates an answer grounded in the retrieved content

---

## 📁 Project Structure

```text
app/
├── api/            # FastAPI routes and request handling
├── core/           # Settings and logging
├── ingestion/      # Document loaders, chunking, metadata pipeline
├── llm/            # LLM client and prompt templates
├── models/         # Pydantic request/response models
├── retrieval/      # Retrieval logic
├── services/       # RAG orchestration layer
└── vectorstore/    # ChromaDB and embedding logic

ui/                 # Streamlit app
scripts/            # Ingestion and index rebuild scripts
data/raw/           # Source documents to ingest
data/vector_db/     # Persistent vector database
logs/               # Application logs
tests/              # Test suite
```

---

## 🧰 Tech Stack

| Layer | Technology |
|------|------------|
| API | `FastAPI`, `Uvicorn` |
| UI | `Streamlit` |
| Vector Store | `ChromaDB` |
| Embeddings | `sentence-transformers` |
| LLM | `Ollama` |
| Chunking | `tiktoken` |
| Validation | `Pydantic` |
| Logging | `loguru` |

---

## ⚙️ Setup Instructions

### 1) Clone the repository

```bash
git clone <your-repo-url>
cd P2.1_manual_doc_rag
```

### 2) Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

> If your environment is missing RAG-specific packages, ensure `chromadb`, `tiktoken`, `pypdf`, `python-docx`, `loguru`, and `ollama` are installed.

### 4) Configure environment variables

Create a `.env` file in the project root:

```env
EMBEDDING_MODEL=all-MiniLM-L6-v2
VECTOR_DB_PATH=data/vector_db
CHUNK_SIZE=500
CHUNK_OVERLAP=50
TOP_K=4
LLM_MODEL=llama3.2
LLM_PROVIDER=ollama
```

Adjust the values to match the embedding model and LLM available on your machine.

### 5) Set up Ollama

Make sure Ollama is installed and the model is available locally:

```bash
ollama pull llama3.2
```

---

## 📥 Ingest Documents

Place your source files inside `data/raw/`, then run:

```bash
python scripts/ingest_documents.py
```

To rebuild the index from scratch:

```bash
python scripts/rebuild_index.py
```

---

## ▶️ Run the Application

### Start the FastAPI backend

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

API will be available at:
- `http://localhost:8001/`
- `http://localhost:8001/docs`

### Start the Streamlit UI

In a separate terminal:

```bash
streamlit run ui/streamlit_app.py
```

---

## 🔌 API Usage

### Health Check

```http
GET /
```

Response:

```json
{
  "message": "Advanced Doc RAG API is running"
}
```

### Query Endpoint

```http
POST /api/v1/query
Content-Type: application/json
```

Request body:

```json
{
  "query": "What does the manual say about maintenance intervals?"
}
```

Example `curl` request:

```bash
curl -X POST "http://localhost:8001/api/v1/query" \
  -H "Content-Type: application/json" \
  -d '{"query":"Summarize the installation steps."}'
```

---

## 🧠 Core Design Principles

This project is intentionally built as a **manual RAG implementation** to provide:

- **Full transparency** into each pipeline step
- **Better customization** than framework-heavy abstractions
- **Clear separation of concerns** for maintainability
- **Production-style structure** suitable for professional portfolios and internal document assistants

---

## ✅ Testing

Run the automated tests with:

```bash
pytest tests/
```

There are also exploratory notebooks and local validation scripts under `notebooks/`.

---

## 📌 Current Capabilities

- Ingests professional and technical documents
- Stores chunk embeddings in a persistent local vector database
- Retrieves top matching chunks for a user query
- Generates grounded answers using retrieved context only
- Exposes both an API and a lightweight web UI

---

## 🔮 Possible Enhancements

- Add citation rendering and source highlighting
- Introduce reranking for better retrieval quality
- Add authentication and rate limiting to the API
- Support batch ingestion and document deletion workflows
- Containerize deployment with Docker
- Add evaluation metrics for retrieval and answer quality

---

## 👤 Intended Use Cases

- Policy and compliance document assistants
- Equipment or maintenance manual search
- Internal knowledge base question answering
- SOP and operations document lookup
- Portfolio demonstration of framework-free RAG engineering

---

## 📜 License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.
