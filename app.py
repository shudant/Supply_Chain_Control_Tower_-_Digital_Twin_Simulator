
from pathlib import Path
import json
import os

import pandas as pd

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    jsonify,
    send_from_directory
)

from werkzeug.utils import secure_filename

from config import Config

from src.core.logging_config import configure_logging
from src.core.exceptions import (
    SupplyChainError,
    DatasetError,
    ModelTrainingError
)

from src.data_engineering.etl import ETLPipeline

from src.ml.model_selection import ModelTrainer, DelayPredictor

# =====================================================
# 1. FLASK APPLICATION CONFIGURATION
# =====================================================

app = Flask(__name__)
app.config.from_object(Config)

app.secret_key = app.config["SECRET_KEY"]

# Ensure all required folders exist.
for folder in (
    app.config["UPLOAD_FOLDER"],
    app.config["PROCESSED_FOLDER"],
    app.config["REPORT_FOLDER"],
    app.config["MODEL_FOLDER"],
    app.config["LOG_FOLDER"]
):
    Path(folder).mkdir(parents=True, exist_ok=True)

# Configure application logging.
logger = configure_logging(
    Path(app.config["LOG_FOLDER"])
)

# File paths.
CLEAN_FILE = (
    Path(app.config["PROCESSED_FOLDER"])
    / "supply_chain_clean.csv"
)

MODEL_FILE = (
    Path(app.config["MODEL_FOLDER"])
    / "best_delay_model.joblib"
)

# CSV / Excel upload limit: 150 MB.
app.config["MAX_CONTENT_LENGTH"] = 150 * 1024 * 1024



# =====================================================
# APPLICATION START
# =====================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
