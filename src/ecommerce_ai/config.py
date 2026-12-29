"""Manage project configuration and portable resource paths."""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = Path(os.getenv("ECOMMERCE_DATA_DIR", "data")).expanduser()

if not DATA_DIR.is_absolute():
    DATA_DIR = PROJECT_ROOT / DATA_DIR

DATA_DIR = DATA_DIR.resolve()

RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

ECOMMERCE_DATA_DIR = RAW_DATA_DIR / "ecommerce"
DEEPFASHION_DATA_DIR = RAW_DATA_DIR / "deepfashion"
FASHION_AI_DATA_DIR = RAW_DATA_DIR / "fashion_ai"

CONFIG_DIR = PROJECT_ROOT / "configs"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
CHECKPOINT_DIR = PROJECT_ROOT / "checkpoints"
