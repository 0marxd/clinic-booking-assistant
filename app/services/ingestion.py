from pathlib import Path
from app.core.config import DOCS_DIR, ALLOWED_EXTENSIONS, MAX_UPLOAD_BYTES
from app.services.chunking import chunk_text
from app.db import connect

def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    raise ValueError("Unsupported file type")

def ingest_documents() -> int:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    inserted = 0
    with connect() as conn:
        conn.execute("DELETE FROM chunks")
        for path in DOCS_DIR.iterdir():
            if not path.is_file() or path.suffix.lower() not in ALLOWED_EXTENSIONS:
                continue
            if path.stat().st_size > MAX_UPLOAD_BYTES:
                continue
            for chunk in chunk_text(extract_text(path)):
                conn.execute("INSERT INTO chunks(source, content) VALUES (?, ?)",
                             (path.name, chunk))
                inserted += 1
    return inserted
