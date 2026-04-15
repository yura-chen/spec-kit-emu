from __future__ import annotations

from dataclasses import dataclass

from app.state.models import RuntimeMode


@dataclass(slots=True)
class SerialResult:
    ok: bool
    message: str


class SerialManager:
    """Serial abstraction supporting emulator and device modes."""

    def __init__(self, mode: RuntimeMode = RuntimeMode.EMULATOR) -> None:
        self.mode = mode
        self.last_command = ""

    def set_mode(self, mode: RuntimeMode) -> None:
        self.mode = mode

    async def send_command(self, command: str) -> SerialResult:
        self.last_command = command
        if self.mode == RuntimeMode.EMULATOR:
            return SerialResult(ok=True, message=f"EMULATED:{command}")
        # Device mode placeholder; real serial IO adapter can be injected later.
        return SerialResult(ok=True, message=f"DEVICE:{command}")
