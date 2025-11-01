# Project Samarth - Prototype (Minimal, mock-data)
This repository contains a minimal end-to-end prototype for **Project Samarth**: an agriculture + climate Q&A prototype.
It uses a small FastAPI backend (with mock SQLite data) and a minimal frontend (vanilla JS) to demonstrate the "ask -> answer + citations" workflow.

## What is included
- backend/
  - app.py         (FastAPI app exposing /ask)
  - init_db.py     (creates a small SQLite DB with sample rainfall & crop production data)
  - sample_data.sqlite (pre-created sample DB)
  - Dockerfile
- frontend/
  - index.html     (simple chat UI)
  - app.js         (frontend logic)
- docker-compose.yml
- loom_script.md   (2-minute script & storyboard for your Loom video)

## Run locally (without Docker)
Requires Python 3.10+.
1. Create and activate a virtualenv (recommended)
2. Install dependencies:
   ```bash
   pip install fastapi uvicorn python-multipart
   ```
3. Start the backend:
   ```bash
   python backend/app.py
   ```
   The backend runs on http://localhost:8000
4. Open the frontend file `frontend/index.html` in a browser (double-click or `python -m http.server` in the frontend folder).
5. Ask questions in the UI. The backend uses mock sample data and returns answers with dataset citations.

## Notes
- This is a minimal prototype using mock data to demonstrate the pipeline. Replace the ingest/normalize components with real fetchers for data.gov.in and IMD for a full solution.
- See `loom_script.md` for the exact 2-minute recording script.
