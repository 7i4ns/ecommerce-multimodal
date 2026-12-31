"""验证项目路径配置及跨平台路径管理。"""

from ecommerce_ai.config import (
    DATA_DIR,
    DEEPFASHION_DATA_DIR,
    ECOMMERCE_DATA_DIR,
    FASHION_AI_DATA_DIR,
    PROJECT_ROOT,
    RAW_DATA_DIR,
)


def test_project_root() -> None:
    """验证项目根目录是否正确定位。"""
    assert (PROJECT_ROOT / "pyproject.toml").is_file()


def test_data_dir_is_absolute() -> None:
    """验证解析后的数据根目录是否为绝对路径。"""
    assert DATA_DIR.is_absolute()


def test_raw_data_dir() -> None:
    """验证原始数据目录结构是否正确。"""
    assert RAW_DATA_DIR == DATA_DIR / "raw"


def test_ecommerce_data_dir() -> None:
    """验证电商数据集路径是否正确。"""
    assert ECOMMERCE_DATA_DIR == RAW_DATA_DIR / "ecommerce"


def test_deepfashion_data_dir() -> None:
    """验证 DeepFashion 数据集路径是否正确。"""
    assert DEEPFASHION_DATA_DIR == RAW_DATA_DIR / "deepfashion"


def test_fashion_ai_data_dir() -> None:
    """验证 FashionAI 数据集路径是否正确。"""
    assert FASHION_AI_DATA_DIR == RAW_DATA_DIR / "fashion_ai"
