# ML Service — SurakshaNet

Python 3.11 + FastAPI + LangGraph + LangChain + sentence-transformers

## Overview
The ML Service is the intelligence core of SurakshaNet. It exposes a FastAPI HTTP server that the backend calls when a new session is submitted. Internally it runs a **LangGraph state machine** that orchestrates 8 nodes from intake to registry update, producing a structured verdict, full audit trail, and an MHA-format alert document.

## Tech Stack
- FastAPI (async HTTP server)
- LangGraph (state machine orchestration)
- LangChain (RAG retrieval chains)
- sentence-transformers (embedding generation)
- scikit-learn + XGBoost (NLP classifier)
- ChromaDB (vector store for RAG)
- google-generativeai / openai (LLM for synthesis + alert generation)
- Motor (async MongoDB client for registry reads/writes)
- pydantic v2 (data validation)

## Getting Started
```bash
python -m venv .venv
# Linux/Mac:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs auto-generated at: http://localhost:8000/docs

## Folder Structure
```
app/
  main.py           # FastAPI app, route definitions
  graph/            # LangGraph nodes (one file per node)
    intake.py
    reputation_check.py
    classify.py
    rag_retrieve.py
    verdict_synthesize.py
    escalation_decide.py
    alert_generate.py
    registry_update.py
    pipeline.py     # Assembles the full LangGraph StateGraph
  rag/
    retriever.py    # LangChain retrieval setup
    vectorstore.py  # ChromaDB / FAISS config
  models/
    classifier.py   # Training script (BERT/XGBoost)
    inference.py    # Inference wrapper used by classify node
data/
  download.py       # Kaggle + UCI dataset download scripts
  prepare.py        # Cleaning, splitting, embedding prep
```

## Owner
Kritik — `feature/ml-service`
