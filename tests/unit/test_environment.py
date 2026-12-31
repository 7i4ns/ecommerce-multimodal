"""验证项目基础开发环境。"""

import sys

import ecommerce_ai


def test_python_version() -> None:
    """验证 Python 版本是否满足项目最低要求。"""
    assert sys.version_info >= (3, 10)


def test_package_import() -> None:
    """验证项目核心 Python 包是否能够正常导入。"""
    assert ecommerce_ai.__name__ == "ecommerce_ai"
