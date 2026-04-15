from __future__ import annotations

from app.settings.repository import SettingsRepository
from app.state.models import DeviceSettingsProfile


def test_settings_persistence_roundtrip(temp_settings_dir) -> None:
    repo = SettingsRepository(base_dir=temp_settings_dir)
    settings = DeviceSettingsProfile()
    settings.x_client_type = "integration-test"
    repo.save(settings)
    loaded = repo.load()
    assert loaded.x_client_type == "integration-test"


def test_settings_corruption_falls_back_to_defaults(temp_settings_dir) -> None:
    repo = SettingsRepository(base_dir=temp_settings_dir)
    repo.base_dir.mkdir(parents=True, exist_ok=True)
    repo.settings_file.write_text("{", encoding="utf-8")
    loaded = repo.load()
    assert loaded.x_client_id == "ms-lamp-service"
