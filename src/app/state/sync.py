from __future__ import annotations

from app.state.models import ChannelName
from app.state.store import RuntimeStateStore


async def apply_ws_action(
    store: RuntimeStateStore,
    *,
    channel: ChannelName,
    payload: dict[str, object],
    action: str,
) -> None:
    await store.set_channel_state(
        channel,
        power=payload.get("power"),
        brightness=payload.get("brightness"),
        rgb=payload.get("rgb"),
        mode=payload.get("mode"),
        source="ws",
        last_command=action,
    )


async def apply_external_state(
    store: RuntimeStateStore,
    *,
    channel: ChannelName,
    payload: dict[str, object],
) -> None:
    await store.set_channel_state(
        channel,
        power=payload.get("power"),
        brightness=payload.get("brightness"),
        rgb=payload.get("rgb"),
        mode=payload.get("mode"),
        source="external_mirror",
        last_command="external_state",
    )
