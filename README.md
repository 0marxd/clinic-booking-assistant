# Clinic Booking Assistant

A bilingual (Arabic/English) clinic assistant built with Python, FastAPI, SQLite, document ingestion, retrieval-grounded answers, and safe appointment booking.

## Features
- FastAPI API with validated request/response schemas.
- Secure PDF/TXT/MD ingestion with file-size and extension checks.
- Text chunking with source metadata.
- Lightweight hybrid retrieval (TF-IDF lexical ranking + keyword overlap).
- Answers grounded in clinic documents; returns an explicit fallback when evidence is weak.
- Appointment booking with slot-conflict protection and idempotency key.
- SQLite persistence and Docker support.

> This is a learning starter project. It does not connect to a real clinic or process real patient data.

## Quick start (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

## Add clinic documents
Place `.txt` or `.md` files in `data/clinic_docs/`, then call:
`POST /api/v1/knowledge/ingest`

PDF ingestion is supported when `pypdf` is installed.

## Main endpoints
- `GET /health`
- `POST /api/v1/knowledge/ingest`
- `POST /api/v1/chat`
- `GET /api/v1/appointments/slots?date=YYYY-MM-DD`
- `POST /api/v1/appointments`

## Example chat request
```json
{"message":"What are the clinic working hours?","language":"en"}
```

## Example booking request
```json
{
  "patient_name":"Test Patient",
  "phone":"+201000000000",
  "doctor":"General Practitioner",
  "date":"2026-12-24",
  "time":"10:00",
  "idempotency_key":"demo-booking-001"
}
```

## Project structure
```text
app/
  api/routes.py
  core/config.py
  db.py
  main.py
  schemas.py
  services/
    booking.py
    chunking.py
    ingestion.py
    retrieval.py
    answering.py
data/clinic_docs/
tests/
Dockerfile
```

## Safety notes
- Do not upload real patient records to this demo.
- The assistant only answers from retrieved clinic content.
- Booking validates required fields and prevents double-booking.
- Add authentication, authorization, audit logging, encryption, and a real consent/privacy workflow before any production use.
