from __future__ import annotations

import asyncio
from copy import deepcopy
from datetime import datetime, timezone
from typing import Any, Callable

from app.state.models import ChannelName, ChannelState, RuntimeState


class RuntimeStateStore:
    """Single-writer store for deterministic state updates."""

    def __init__(self, initial: RuntimeState | None = None) -> None:
        self._state = initial or RuntimeState()
        self._lock = asyncio.Lock()

    async def snapshot(self) -> RuntimeState:
        async with self._lock:
            return deepcopy(self._state)

    async def apply(self, updater: Callable[[RuntimeState], None]) -> RuntimeState:
        async with self._lock:
            updater(self._state)
            self._state.version += 1
            return deepcopy(self._state)

    async def set_channel_state(
        self,
        channel: ChannelName,
        *,
        power: bool | None = None,
        brightness: int | None = None,
        rgb: dict[str, int] | None = None,
        mode: str | None = None,
        source: str = "ui",
        last_command: str = "set_state",
    ) -> RuntimeState:
        def _update(state: RuntimeState) -> None:
            current = state.channels[channel]
            data: dict[str, Any] = current.model_dump()
            if power is not None:
                data["power"] = power
            if brightness is not None:
                data["brightness"] = brightness
            if rgb is not None:
                data["rgb"] = rgb
            if mode is not None:
                data["mode"] = mode
            data["source"] = source
            data["last_command"] = last_command
            data["updated_at"] = datetime.now(timezone.utc)
            state.channels[channel] = ChannelState(**data)

        return await self.apply(_update)
