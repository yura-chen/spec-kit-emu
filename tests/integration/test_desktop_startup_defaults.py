from __future__ import annotations

from app.state.models import DeviceSettingsProfile


def test_desktop_startup_defaults() -> None:
    defaults = DeviceSettingsProfile()
    assert defaults.ui.default_mode == "compact"
    assert defaults.ui.always_on_top is True
    assert defaults.x_client_id == "ms-lamp-service"
