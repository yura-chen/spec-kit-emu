from __future__ import annotations

import json
from pathlib import Path

from platformdirs import user_data_dir

from app.state.models import DeviceSettingsProfile


class SettingsRepository:
    def __init__(self, base_dir: Path | None = None) -> None:
        if base_dir is None:
            base_dir = Path(user_data_dir("brightlight-led-emulator", "nemocampus"))
        self.base_dir = base_dir
        self.settings_file = self.base_dir / "settings.json"

    def load(self) -> DeviceSettingsProfile:
        try:
            if not self.settings_file.exists():
                return DeviceSettingsProfile()
            data = json.loads(self.settings_file.read_text(encoding="utf-8"))
            return DeviceSettingsProfile(**data)
        except Exception:
            # Safe fallback to defaults for corrupted settings files.
            return DeviceSettingsProfile()

    def save(self, settings: DeviceSettingsProfile) -> None:
        self.base_dir.mkdir(parents=True, exist_ok=True)
        tmp_file = self.settings_file.with_suffix(".tmp")
        tmp_file.write_text(settings.model_dump_json(indent=2), encoding="utf-8")
        tmp_file.replace(self.settings_file)
