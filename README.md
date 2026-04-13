# FastAPI Document Search Service

FastAPI service for document ingestion and semantic search. Upload PDF/TXT files, extract and chunk text, generate embeddings with Sentence Transformers, and run cosine-similarity search with a configurable minimum similarity threshold.

## Features
- PDF/TXT upload and text extraction
- Chunking with overlap
- Embedding generation with Sentence Transformers
- Semantic search with `min_score` filtering
- In-memory storage for documents and chunks

## Tech Stack
- FastAPI, Uvicorn
- Sentence Transformers (PyTorch)
- pdfplumber

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run
From the `backend` folder:
```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints
- `POST /upload/` — upload a PDF/TXT and ingest
- `GET /documents/` — list documents
- `GET /documents/{document_id}` — get document
- `GET /documents/{document_id}/chunks` — list chunks
- `POST /search/` — search with `query`, `document_id`, `top_k`, `min_score`

## Notes
- For best results, search using phrases rather than single words.
- Tune `min_score` depending on your content and desired strictness.
