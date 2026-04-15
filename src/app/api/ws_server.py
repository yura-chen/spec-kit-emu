from __future__ import annotations

import json

from fastapi import APIRouter, Request, WebSocket, WebSocketDisconnect

from app.state.models import ChannelName

router = APIRouter(tags=["ws"])


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket) -> None:
    await websocket.accept()
    app = websocket.app
    clients: set[WebSocket] = app.state.ws_clients
    translator = app.state.translator
    store = app.state.state_store
    clients.add(websocket)
    try:
        while True:
            raw = await websocket.receive_text()
            data = json.loads(raw)
            action = data.get("action")
            request_id = data.get("request_id", "")
            channel_value = data.get("channel", "A")
            channel = ChannelName(channel_value)
            payload = data.get("payload", {})

            if action == "set_color":
                await translator.set_color(channel, payload["rgb"], payload.get("brightness"))
            elif action == "set_state":
                await translator.set_state(channel, payload)
            elif action == "command":
                await translator.passthrough(payload.get("raw", ""))

            snapshot = await store.snapshot()
            response = {
                "request_id": request_id,
                "ok": True,
                "action": action,
                "state_version": snapshot.version,
                "state": snapshot.model_dump(mode="json"),
            }
            await websocket.send_json(response)
    except WebSocketDisconnect:
        clients.discard(websocket)
    except Exception as exc:
        await websocket.send_json(
            {
                "request_id": "",
                "ok": False,
                "error": {"code": "WS_ERROR", "message": str(exc)},
            }
        )
        clients.discard(websocket)


@router.get("/api/status")
async def status(request: Request) -> dict[str, object]:
    snapshot = await request.app.state.state_store.snapshot()
    return {
        "ok": True,
        "action": "status",
        "state_version": snapshot.version,
        "state": snapshot.model_dump(mode="json"),
    }
