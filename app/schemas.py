from pydantic import BaseModel, Field
from typing import Literal

class ChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=2000)
    language: Literal["ar", "en"] = "en"

class SourceItem(BaseModel):
    source: str
    excerpt: str

class ChatResponse(BaseModel):
    answer: str
    grounded: bool
    sources: list[SourceItem] = []

class BookingRequest(BaseModel):
    patient_name: str = Field(min_length=2, max_length=100)
    phone: str = Field(min_length=7, max_length=30)
    doctor: str = Field(min_length=2, max_length=100)
    date: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    time: str = Field(pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    idempotency_key: str = Field(min_length=8, max_length=100)

class BookingResponse(BaseModel):
    booking_id: int
    status: str
    patient_name: str
    doctor: str
    date: str
    time: str
