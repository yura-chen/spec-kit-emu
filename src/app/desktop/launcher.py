from __future__ import annotations

import threading
import time

import uvicorn

from app.desktop.window import launch_window
from app.main import create_app


def _run_server(host: str, port: int) -> None:
    uvicorn.run(create_app(), host=host, port=port, log_level="info")


def main() -> None:
    host = "127.0.0.1"
    port = 8765
    thread = threading.Thread(target=_run_server, args=(host, port), daemon=True)
    thread.start()
    time.sleep(0.8)
    launch_window(f"http://{host}:{port}/", always_on_top=True)


if __name__ == "__main__":
    main()
