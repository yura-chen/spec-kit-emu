# BrightLight LED Emulator

BrightLight LED emulator with:

- Protocol-compatible channel A/B command handling
- Compact and details UI modes served from HTML assets
- Shared runtime state between UI and WebSocket API
- Emulator mode and real-device mode switching
- Settings persistence on stable OS-specific runtime paths
- Desktop packaging via PyInstaller (macOS and Windows)

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m app.main --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765/`.

## WebSocket API

- `set_state`
- `set_color`
- `command`
- `status`

See `specs/001-brightlight-led-emulator/contracts/websocket-protocol.md`.
