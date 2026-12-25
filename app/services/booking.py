from datetime import date
from sqlite3 import IntegrityError
from app.db import connect

def create_booking(payload):
    requested_date = date.fromisoformat(payload.date)
    if requested_date < date.today():
        raise ValueError("Booking date cannot be in the past")
    with connect() as conn:
        existing = conn.execute(
            "SELECT * FROM appointments WHERE idempotency_key=?",
            (payload.idempotency_key,)
        ).fetchone()
        if existing:
            return dict(existing)
        cur = conn.execute('''INSERT INTO appointments
            (patient_name, phone, doctor, date, time, idempotency_key)
            VALUES (?, ?, ?, ?, ?, ?)''',
            (payload.patient_name, payload.phone, payload.doctor,
             payload.date, payload.time, payload.idempotency_key))
        row = conn.execute("SELECT * FROM appointments WHERE id=?", (cur.lastrowid,)).fetchone()
        return dict(row)

def list_slots(day: str, doctor: str):
    all_slots = ["09:00", "09:30", "10:00", "10:30", "11:00", "11:30", "12:00"]
    with connect() as conn:
        booked = {r["time"] for r in conn.execute(
            "SELECT time FROM appointments WHERE date=? AND doctor=?", (day, doctor)
        ).fetchall()}
    return [slot for slot in all_slots if slot not in booked]
