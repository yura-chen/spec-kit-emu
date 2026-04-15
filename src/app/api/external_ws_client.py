from __future__ import annotations

import asyncio
import json
from collections.abc import Awaitable, Callable

import websockets

from app.lib.logging import get_logger, log_event


class ExternalWsMirrorClient:
    def __init__(
        self,
        *,
        on_event: Callable[[dict[str, object]], Awaitable[None]],
    ) -> None:
        self.on_event = on_event
        self._task: asyncio.Task[None] | None = None
        self._logger = get_logger("brightlight.external_ws")

    def start(self, url: str, x_client_id: str, x_client_type: str) -> None:
        if self._task and not self._task.done():
            self._task.cancel()
        self._task = asyncio.create_task(
            self._run(url=url, x_client_id=x_client_id, x_client_type=x_client_type)
        )

    async def stop(self) -> None:
        if self._task and not self._task.done():
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass

    async def _run(self, *, url: str, x_client_id: str, x_client_type: str) -> None:
        headers = [("x-client-id", x_client_id), ("x-client-type", x_client_type)]
        try:
            async with websockets.connect(url, additional_headers=headers) as ws:
                log_event(self._logger, "external_ws_connected", url=url)
                async for message in ws:
                    payload = json.loads(message)
                    await self.on_event(payload)
        except Exception as exc:
            log_event(self._logger, "external_ws_error", error=str(exc))
