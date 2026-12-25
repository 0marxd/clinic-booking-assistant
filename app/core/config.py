from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
DOCS_DIR = DATA_DIR / "clinic_docs"
DB_PATH = DATA_DIR / "clinic.db"
MAX_UPLOAD_BYTES = 5 * 1024 * 1024
ALLOWED_EXTENSIONS = {".txt", ".md", ".pdf"}
MIN_RETRIEVAL_SCORE = 0.05
