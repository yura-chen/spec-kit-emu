# Quickstart: BrightLight LED Emulator

## Prerequisites

- Python 3.11+
- pip and virtual environment tooling
- (Optional, device mode) serial device connected and accessible

## 1) Set up environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## 2) Run in localhost mode

```bash
python -m app.main --host 127.0.0.1 --port 8765
```

Open:
- UI page: `http://127.0.0.1:8765/`
- WebSocket endpoint: `ws://127.0.0.1:8765/ws`

Expected defaults:
- Compact mode shown on startup
- Always-on-top behavior applied in desktop shell mode
- `x-client-id` defaults to `ms-lamp-service`

## 3) Desktop run (development)

```bash
python -m app.desktop.launcher
```

The desktop launcher starts the local runtime and opens the HTML UI shell.

## 4) Build desktop app with PyInstaller

### macOS

```bash
PYINSTALLER_CONFIG_DIR=.pyinstaller pyinstaller packaging/brightlight-macos.spec
```

### Windows

```bash
PYINSTALLER_CONFIG_DIR=.pyinstaller pyinstaller packaging/brightlight-windows.spec
```

Artifacts are produced under `dist/`.

## 5) Smoke-test key workflows

1. Compact mode: update A/B channel and verify lamp circles + status update.
2. Details -> Control: use color helper and raw command `Send`.
3. Details -> State: verify JSON updates every second.
4. Details -> Device Settings: switch emulator/device mode and save settings.
5. Restart app and verify settings persist.
6. Connect to WebSocket and run actions:
   - `set_state`
   - `set_color`
   - `command`
   - `status`
7. Switch to external source mode and verify remote shadow updates appear locally.

## 6) Test suite

```bash
pytest
```

Recommended focused runs:

```bash
pytest tests/unit
pytest tests/contract
pytest tests/integration
```
