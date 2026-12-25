from fastapi import APIRouter, HTTPException
from app.schemas import ChatRequest, ChatResponse, BookingRequest, BookingResponse
from app.services.answering import answer_question
from app.services.ingestion import ingest_documents
from app.services.booking import create_booking, list_slots

router = APIRouter(prefix="/api/v1")

@router.post("/knowledge/ingest")
def ingest():
    try:
        count = ingest_documents()
        return {"status": "success", "chunks_indexed": count}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return answer_question(request.message, request.language)

@router.get("/appointments/slots")
def slots(date: str, doctor: str = "General Practitioner"):
    try:
        return {"date": date, "doctor": doctor, "available_slots": list_slots(date, doctor)}
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date")

@router.post("/appointments", response_model=BookingResponse)
def book(request: BookingRequest):
    try:
        row = create_booking(request)
        return {"booking_id": row["id"], "status": "confirmed",
                "patient_name": row["patient_name"], "doctor": row["doctor"],
                "date": row["date"], "time": row["time"]}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        if "UNIQUE constraint failed" in str(exc):
            raise HTTPException(status_code=409, detail="This appointment slot is already booked")
        raise
