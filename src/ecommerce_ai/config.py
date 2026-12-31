"""统一管理项目基础配置及跨平台资源路径。"""

import os
from pathlib import Path

# ==================== 项目根目录 ====================

# 根据当前配置文件的位置定位项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ==================== 数据根目录 ====================

# 优先读取环境变量，未设置时使用默认 data 目录
DATA_DIR = Path(os.getenv("ECOMMERCE_DATA_DIR", "data")).expanduser()

# 相对路径统一基于项目根目录解析
if not DATA_DIR.is_absolute():
    DATA_DIR = PROJECT_ROOT / DATA_DIR

# 将数据根目录转换为规范化的绝对路径
DATA_DIR = DATA_DIR.resolve()

# ==================== 数据处理目录 ====================

RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# ==================== 原始数据集目录 ====================

ECOMMERCE_DATA_DIR = RAW_DATA_DIR / "ecommerce"
DEEPFASHION_DATA_DIR = RAW_DATA_DIR / "deepfashion"
FASHION_AI_DATA_DIR = RAW_DATA_DIR / "fashion_ai"

# ==================== 配置与实验产物 ====================

CONFIG_DIR = PROJECT_ROOT / "configs"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
CHECKPOINT_DIR = PROJECT_ROOT / "checkpoints"
