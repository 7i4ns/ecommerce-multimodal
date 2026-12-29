"""Verify the basic project environment."""

import sys

import ecommerce_ai


def test_python_version() -> None:
    """Verify that the Python version meets project requirements."""
    assert sys.version_info >= (3, 10)


def test_package_import() -> None:
    """Verify that the main project package can be imported."""
    assert ecommerce_ai.__name__ == "ecommerce_ai"
