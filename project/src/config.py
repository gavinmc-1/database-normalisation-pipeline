from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Directories
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
NORMALISED_DATA_DIR = PROJECT_ROOT / "data" / "normalised"
DOCS_DIR = PROJECT_ROOT / "docs"
ERD_DIR = DOCS_DIR / "erd"
RENDERED_ERD_DIR = DOCS_DIR / "rendered_erd"

# Database config (environment-driven)
SERVER = os.getenv("SQL_SERVER", r"localhost\SQLEXPRESS")
DATABASE = os.getenv("SQL_DATABASE", "Week4Normalisation")