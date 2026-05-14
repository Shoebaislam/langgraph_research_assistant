# LangGraph Research Assistant

An AI-powered research assistant built using LangChain, LangGraph, LangSmith, FastAPI, and Streamlit.

This project demonstrates a production-style Retrieval-Augmented Generation (RAG) workflow with graph-based orchestration and tracing.

---

# Features

- PDF document ingestion
- Semantic search using vector embeddings
- Retrieval-Augmented Generation (RAG)
- LangGraph workflow orchestration
- LangSmith tracing and observability
- FastAPI backend
- Streamlit frontend
- Chroma vector database

---

# Tech Stack

| Technology | Purpose |
|---|---|
| LangChain | RAG pipeline |
| LangGraph | Workflow orchestration |
| LangSmith | Tracing and debugging |
| FastAPI | Backend API |
| Streamlit | Frontend UI |
| ChromaDB | Vector database |
| OpenAI | LLM + embeddings |

---

# Architecture

```text
User
 ↓
Streamlit Frontend
 ↓
FastAPI Backend
 ↓
LangGraph Workflow
 ├── Retrieve Documents
 ├── Generate Answer
 └── Return Response
 ↓
OpenAI LLM
```

---

# Project Structure

```text
langgraph-research-assistant/
│
├── app/
│   ├── main.py
│   ├── graph.py
│   ├── rag.py
│   └── config.py
│
├── frontend/
│   └── streamlit_app.py
│
├── data/
│   └── sample.pdf
│
├── requirements.txt
├── .env.example
└── README.md
```

---

# Installation

## Clone repository

```bash
git clone https://github.com/Shoebaislam/langgraph_research_assistant.git

cd langgraph_research_assistant
```

---

## Create virtual environment

```bash
py -3.11 -m venv venv
```

Activate environment:

```bash
.\venv\Scripts\activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env`

```env
OPENAI_API_KEY=your_openai_key

LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=research-assistant
```

---

# Run Backend

```bash
uvicorn app.main:app --reload
```

---

# Run Frontend

```bash
streamlit run frontend/streamlit_app.py
```

---

# LangSmith Observability

This project uses LangSmith for:

- tracing
- debugging
- prompt inspection
- latency monitoring
- token usage analysis

---

# Future Improvements

- Multi-document retrieval
- Conversational memory
- Citation support
- Hybrid search
- Docker deployment
- AWS deployment
- Agentic workflows

---

# Interview Topics Covered

This project demonstrates understanding of:

- RAG architecture
- Vector databases
- Embeddings
- Chunking strategies
- LangGraph state workflows
- AI orchestration
- Prompt engineering
- AI observability
- Backend API development

---

# Author

Shoeba Islam
