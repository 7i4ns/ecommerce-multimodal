"""Test portable project path configuration."""

from ecommerce_ai.config import (
    DATA_DIR,
    DEEPFASHION_DATA_DIR,
    ECOMMERCE_DATA_DIR,
    FASHION_AI_DATA_DIR,
    PROJECT_ROOT,
    RAW_DATA_DIR,
)


def test_project_root() -> None:
    """Verify that the project root is correctly located."""
    assert (PROJECT_ROOT / "pyproject.toml").is_file()


def test_data_dir_is_absolute() -> None:
    """Verify that the resolved data directory is absolute."""
    assert DATA_DIR.is_absolute()


def test_raw_data_dir() -> None:
    """Verify the raw data directory structure."""
    assert RAW_DATA_DIR == DATA_DIR / "raw"


def test_ecommerce_data_dir() -> None:
    """Verify the e-commerce dataset path."""
    assert ECOMMERCE_DATA_DIR == RAW_DATA_DIR / "ecommerce"


def test_deepfashion_data_dir() -> None:
    """Verify the DeepFashion dataset path."""
    assert DEEPFASHION_DATA_DIR == RAW_DATA_DIR / "deepfashion"


def test_fashion_ai_data_dir() -> None:
    """Verify the FashionAI dataset path."""
    assert FASHION_AI_DATA_DIR == RAW_DATA_DIR / "fashion_ai"
