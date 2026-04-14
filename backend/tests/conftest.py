"""
Pytest configuration — shared fixtures.
"""

import os
import pytest

# Point tests at a temporary SQLite DB to avoid touching the dev DB
os.environ.setdefault("DATABASE_URL", "sqlite:///./test_marketing.db")
os.environ.setdefault("SECRET_KEY", "test-secret-key")
