from fastapi import FastAPI
from app.api.routes import router
from app.db import init_db

app = FastAPI(title="Clinic Booking Assistant", version="0.1.0",
              description="Bilingual clinic information and appointment booking API")
app.include_router(router)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok"}
