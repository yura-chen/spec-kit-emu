from __future__ import annotations

import pytest

from app.state.models import ChannelName, EventSource
from app.state.sync import apply_external_state
from app.state.store import RuntimeStateStore


@pytest.mark.asyncio
async def test_external_state_mirror_updates_store() -> None:
    store = RuntimeStateStore()
    await apply_external_state(
        store,
        channel=ChannelName.A,
        payload={"power": True, "brightness": 33, "rgb": {"r": 7, "g": 8, "b": 9}},
    )
    snapshot = await store.snapshot()
    assert snapshot.channels[ChannelName.A].brightness == 33
    assert snapshot.channels[ChannelName.A].source == EventSource.EXTERNAL
