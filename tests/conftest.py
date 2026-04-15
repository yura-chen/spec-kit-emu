from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Generator

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.settings.repository import SettingsRepository


@pytest.fixture()
def temp_settings_dir() -> Generator[Path, None, None]:
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture()
def client(temp_settings_dir: Path) -> Generator[TestClient, None, None]:
    app = create_app(settings_repo=SettingsRepository(base_dir=temp_settings_dir))
    with TestClient(app) as test_client:
        yield test_client
