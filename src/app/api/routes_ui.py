from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request

from app.settings.model import SettingsPayload
from app.state.models import ChannelName, DeviceSettingsProfile

router = APIRouter(prefix="/api", tags=["ui"])


@router.get("/state")
async def get_state(request: Request) -> dict[str, object]:
    store = request.app.state.state_store
    snapshot = await store.snapshot()
    return snapshot.model_dump(mode="json")


@router.post("/settings")
async def save_settings(request: Request, payload: SettingsPayload) -> dict[str, object]:
    settings_repo = request.app.state.settings_repo
    store = request.app.state.state_store
    settings_repo.save(payload.settings)

    def _update(state) -> None:
        state.settings = payload.settings

    await store.apply(_update)
    return {"ok": True}


@router.get("/settings")
async def get_settings(request: Request) -> dict[str, object]:
    settings_repo = request.app.state.settings_repo
    settings = settings_repo.load()
    return settings.model_dump(mode="json")


@router.post("/settings/reset")
async def reset_settings(request: Request) -> dict[str, object]:
    settings_repo = request.app.state.settings_repo
    defaults = DeviceSettingsProfile()
    settings_repo.save(defaults)
    return {"ok": True, "settings": defaults.model_dump(mode="json")}


@router.post("/ui/command")
async def send_ui_command(request: Request, payload: dict[str, object]) -> dict[str, object]:
    translator = request.app.state.translator
    action = payload.get("action")
    channel = payload.get("channel")
    data = payload.get("payload", {})

    if action == "set_color" and channel:
        await translator.set_color(ChannelName(channel), data["rgb"], data.get("brightness"))
        return {"ok": True}
    if action == "set_state" and channel:
        await translator.set_state(ChannelName(channel), data)
        return {"ok": True}
    if action == "command":
        raw = payload.get("raw")
        if not isinstance(raw, str):
            raise HTTPException(status_code=400, detail="raw command is required")
        await translator.passthrough(raw)
        return {"ok": True}
    raise HTTPException(status_code=400, detail="Unsupported action")
