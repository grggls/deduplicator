"""Shared test fixtures."""

from __future__ import annotations

import pytest

from deduplicator.config import Settings


@pytest.fixture
def settings() -> Settings:
    """Return a Settings instance with test defaults."""
    return Settings(
        app_name="deduplicator-test",
        debug=True,
        log_level="DEBUG",
    )
