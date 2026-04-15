# Test Report

## Baseline

Executed with:

```bash
pytest
```

## Scope

- Unit tests for state store and settings persistence
- Contract test for WebSocket envelope
- Integration tests for compact/details/API, dual-mode toggling, and external mirroring behavior

## Results

- `pytest`: 13 passed, 0 failed
- `ruff check src tests`: all checks passed
- `pyinstaller` spec validation:
  - `packaging/brightlight-macos.spec` builds successfully
  - `packaging/brightlight-windows.spec` parses/builds successfully on macOS host

## Notes

- PyInstaller was run with `PYINSTALLER_CONFIG_DIR=.pyinstaller` to keep cache writes inside the workspace.
