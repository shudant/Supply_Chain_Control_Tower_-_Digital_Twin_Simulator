from pathlib import Path
import os 

BASE_DIR = Path(__file__).resolve().parent


class Config:

    SECRET_KEY = "change-this-to-a-secure-secret"

    UPLOAD_FOLDER = str(BASE_DIR / "data" / "raw")

    PROCESSED_FOLDER = str(
        BASE_DIR / "data" / "processed"
    )

    REPORT_FOLDER = str(
        BASE_DIR / "reports"
    )

    MODEL_FOLDER = str(
        BASE_DIR / "models"
    )

    LOG_FOLDER = str(
        BASE_DIR / "logs"
    )

    ALLOWED_EXTENSIONS = {"csv", "xlsx", "xls"}