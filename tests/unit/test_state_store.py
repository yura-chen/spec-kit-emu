from __future__ import annotations

import pytest

from app.state.models import ChannelName
from app.state.store import RuntimeStateStore


@pytest.mark.asyncio
async def test_channel_state_transition_updates_version() -> None:
    store = RuntimeStateStore()
    before = await store.snapshot()
    after = await store.set_channel_state(
        ChannelName.A,
        rgb={"r": 255, "g": 0, "b": 0},
        brightness=70,
        power=True,
        source="ui",
        last_command="A:SET RGB 255 0 0",
    )
    assert after.version == before.version + 1
    assert after.channels[ChannelName.A].rgb.r == 255
    assert after.channels[ChannelName.A].brightness == 70
