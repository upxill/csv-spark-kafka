"""Pytest configuration and fixtures."""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest


@pytest.fixture
def monkeypatch_env():
    """Provide environment variable manipulation."""
    return pytest.MonkeyPatch()
