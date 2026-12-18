"""Application settings."""
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, "library.db")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

# Intentionally insecure: secrets written directly in the source code.
SECRET_KEY = "library-secret-key-123"
ADMIN_PASSWORD = "admin123"
API_TOKEN = "sk_live_51H8exampleexampleexample"

DEBUG = True
LOAN_DAYS = 14
FINE_PER_DAY = 5
