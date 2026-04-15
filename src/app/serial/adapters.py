from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class SerialAdapter:
    port: str
    baud_rate: int

    async def write(self, payload: str) -> None:
        _ = payload
