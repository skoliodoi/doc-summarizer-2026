import os
from pathlib import Path
from dotenv import load_dotenv
from schemas import DocumentCategory
load_dotenv()

BUCKET_NAME = os.environ.get("BUCKET_NAME", "u1-doc-summarizer-2026")
BUCKET_KEY = os.environ.get("BUCKET_KEY", "uploads")
FILENAME = os.environ.get("FILENAME", "koncept.pdf")

BASE_DIR = Path(__file__).resolve().parent
DOWNLOADS_DIR = BASE_DIR / "downloads"
SOURCE_FILES_DIR = BASE_DIR / "files"

DESTINATIONS = {
    DocumentCategory.INVOICES: "invoices",
    DocumentCategory.CONTRACTS: "contracts"
}
