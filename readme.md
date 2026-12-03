# RAG Project — Document Q&A

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about documents and receive context-aware answers using locally hosted Large Language Models.

The project explores the fundamentals of RAG architecture, combining semantic search, vector embeddings, and LLM-based response generation.

## Architecture

The application follows a modular architecture, separating document ingestion, embedding generation, vector storage, retrieval, and response generation.

### RAG Workflow

```mermaid
flowchart TD
    A[User Question] --> B[Retriever]
    B --> C[Generate Query Embedding]
    C --> D[PostgreSQL + pgvector]
    D --> E[Retrieve Relevant Chunks]
    E --> F[Context Builder]
    F --> G[Llama 3.2]
    G --> H[Generated Answer]

    subgraph Ingestion Pipeline
        I[Documents: PDF / TXT] --> J[Document Loader]
        J --> K[Text Chunking]
        K --> L[Embedding Generation]
        L --> M[PostgreSQL + pgvector]
    end
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Ollama | Local LLM execution |
| Llama 3.2 | Response generation |
| Nomic Embed Text | Text embeddings |
| PostgreSQL | Data persistence |
| pgvector | Vector similarity search |
| Docker | Database containerization |

## Current Features

- Document loading (TXT and PDF)
- Text chunking with overlap
- Embedding generation using Nomic Embed Text
- Vector persistence with PostgreSQL and pgvector
- Semantic search using cosine distance
- Modular ingestion and retrieval pipelines

## Project Structure

```text
rag-project/
├── documents/
├── src/
│   ├── ingestion/
│   ├── embeddings/
│   ├── database/
│   ├── retrieval/
│   └── generation/
├── docker-compose.yml
├── requirements.txt
└── .env
```

## Getting Started

### Prerequisites

- Python 3.12+
- Docker
- Ollama

### 1. Clone the repository

```bash
git clone <repository-url>
cd rag-project
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the models

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

### 5. Start PostgreSQL

```bash
docker compose up -d
```

### 6. Configure environment variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://rag_user:rag_password@localhost:5432/rag_db
```

## Learning Goals

This project is being developed as a hands-on exploration of AI Engineering concepts:

- Retrieval-Augmented Generation (RAG)
- Embeddings and semantic search
- Vector databases
- Context construction
- LLM integration
- Modular AI application architecture

## Project Status

**In development.**

The document ingestion pipeline and semantic retrieval are implemented. LLM-based answer generation and further retrieval improvements are planned.

---

Built as a practical AI Engineering portfolio project.