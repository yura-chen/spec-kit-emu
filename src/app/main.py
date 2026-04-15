from __future__ import annotations

import argparse
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes_ui import router as ui_router
from app.api.ws_server import router as ws_router
from app.protocol.translator import CommandTranslator
from app.serial.manager import SerialManager
from app.settings.repository import SettingsRepository
from app.state.models import RuntimeState
from app.state.store import RuntimeStateStore


def create_app(settings_repo: SettingsRepository | None = None) -> FastAPI:
    app = FastAPI(title="BrightLight LED Emulator")
    settings_repo = settings_repo or SettingsRepository()
    settings = settings_repo.load()

    state = RuntimeState(settings=settings)
    state_store = RuntimeStateStore(state)
    serial_manager = SerialManager(mode=settings.runtime_mode)
    translator = CommandTranslator(serial_manager=serial_manager, state_store=state_store)

    app.state.settings_repo = settings_repo
    app.state.state_store = state_store
    app.state.serial_manager = serial_manager
    app.state.translator = translator
    app.state.ws_clients = set()

    app.include_router(ui_router)
    app.include_router(ws_router)

    ui_dir = Path(__file__).resolve().parents[1] / "assets" / "ui"
    app.mount("/assets", StaticFiles(directory=str(ui_dir)), name="assets")

    @app.get("/")
    async def index() -> FileResponse:
        return FileResponse(ui_dir / "index.html")

    return app


def main() -> None:
    parser = argparse.ArgumentParser(description="Run BrightLight LED emulator")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8765, type=int)
    args = parser.parse_args()
    uvicorn.run("app.main:create_app", host=args.host, port=args.port, factory=True)


if __name__ == "__main__":
    main()
