from __future__ import annotations

from app.serial.manager import SerialManager
from app.state.models import RuntimeMode


def test_serial_manager_mode_switch() -> None:
    manager = SerialManager()
    assert manager.mode == RuntimeMode.EMULATOR
    manager.set_mode(RuntimeMode.DEVICE)
    assert manager.mode == RuntimeMode.DEVICE
