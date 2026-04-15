from __future__ import annotations

from app.protocol.parser import parse_raw_command
from app.serial.manager import SerialManager
from app.state.models import ChannelName
from app.state.store import RuntimeStateStore


class CommandTranslator:
    """Translates UI/WS actions into serial/emulator command logic."""

    def __init__(self, serial_manager: SerialManager, state_store: RuntimeStateStore) -> None:
        self.serial_manager = serial_manager
        self.state_store = state_store

    async def set_color(self, channel: ChannelName, rgb: dict[str, int], brightness: int | None) -> None:
        command = f"{channel.value}:SET RGB {rgb['r']} {rgb['g']} {rgb['b']}"
        await self.serial_manager.send_command(command)
        await self.state_store.set_channel_state(
            channel,
            rgb=rgb,
            brightness=brightness,
            power=True,
            source="ws",
            last_command=command,
        )

    async def set_state(self, channel: ChannelName, payload: dict[str, object]) -> None:
        await self.serial_manager.send_command(f"{channel.value}:SET STATE")
        await self.state_store.set_channel_state(
            channel,
            power=payload.get("power"),
            brightness=payload.get("brightness"),
            rgb=payload.get("rgb"),
            mode=payload.get("mode"),
            source="ws",
            last_command=f"{channel.value}:SET STATE",
        )

    async def passthrough(self, raw: str) -> None:
        parsed = parse_raw_command(raw)
        await self.serial_manager.send_command(raw)
        if parsed.action == "SET" and len(parsed.args) >= 4 and parsed.args[0] == "RGB":
            rgb = {"r": int(parsed.args[1]), "g": int(parsed.args[2]), "b": int(parsed.args[3])}
            await self.state_store.set_channel_state(
                parsed.channel,
                rgb=rgb,
                power=True,
                source="ws",
                last_command=raw,
            )
