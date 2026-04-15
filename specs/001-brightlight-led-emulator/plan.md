# Implementation Plan: BrightLight LED Emulator

**Branch**: `001-brightlight-led-emulator` | **Date**: 2026-04-15 | **Spec**: `/Users/yurii.chen/projects/www/nemocampus/ai-based/led-lamp-emu/specs/001-brightlight-led-emulator/spec.md`
**Input**: Feature specification from `/specs/001-brightlight-led-emulator/spec.md`

## Summary

Build a protocol-compatible BrightLight emulator that supports channels A/B, compact and
details UI modes based on provided screenshots, and a shared runtime state used by both
UI and integration interfaces. The technical approach uses a Python desktop/web hybrid:
a serial-first command engine, a WebSocket translation layer on top of it, and a single
HTML assets UI rendered in desktop packaging (PyInstaller for macOS/Windows) and
localhost web mode.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: FastAPI, Uvicorn, WebSockets (`websockets`), PySerial, Pydantic, Jinja2 (or static HTML serving), platformdirs, PyInstaller  
**Storage**: Local JSON settings file in OS-specific writable app-data path  
**Testing**: pytest, pytest-asyncio, anyio, Playwright (UI smoke), golden JSON fixtures for protocol parsing  
**Target Platform**: macOS + Windows desktop app, plus localhost browser access  
**Project Type**: Desktop app + local web service emulator  
**Performance Goals**: Command-to-state update p95 < 100ms locally; state polling endpoint supports 1s refresh with no visible lag  
**Constraints**: Must preserve protocol fidelity from Brightlight controller PDF; default compact window must be always-on-top in desktop mode; no state divergence between UI and API  
**Scale/Scope**: Single-user local runtime, dual channels A/B, one local serial session, one active external WebSocket mirror session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Python-First Maintainability**: PASS  
  Plan uses Python 3.11+, typed domain models, and bounded modules (`protocol`, `state`,
  `transport`, `ui`, `settings`).
- **II. Protocol Fidelity Over Convenience**: PASS  
  Protocol commands and responses are driven from documented command grammar and tested
  against fixture vectors extracted from the PDF.
- **III. Test-First Emulation Safety**: PASS  
  Tasks will start with failing unit/contract tests for parser, state transitions,
  WebSocket actions, and serial passthrough behavior.
- **IV. Deterministic State and Time Control**: PASS  
  State transition service uses injected clock and serialized event queue to ensure
  deterministic updates and stable polling.
- **V. Observability and Backward Compatibility**: PASS  
  Structured logs for inbound command, mapped operation, and resulting state; contract
  versioning retained for WebSocket message envelope.

Post-design re-check: PASS (no violations introduced in Phase 1 artifacts).

## Project Structure

### Documentation (this feature)

```text
specs/001-brightlight-led-emulator/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── websocket-protocol.md
│   └── state-schema.json
└── tasks.md
```

### Source Code (repository root)

```text
src/
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── ws_server.py
│   │   └── routes_ui.py
│   ├── protocol/
│   │   ├── parser.py
│   │   ├── commands.py
│   │   └── translator.py
│   ├── serial/
│   │   ├── manager.py
│   │   └── adapters.py
│   ├── state/
│   │   ├── models.py
│   │   ├── store.py
│   │   └── sync.py
│   ├── settings/
│   │   ├── model.py
│   │   └── repository.py
│   └── desktop/
│       ├── launcher.py
│       └── window.py
├── assets/
│   ├── ui/
│   │   ├── index.html
│   │   ├── styles.css
│   │   └── app.js
│   └── references/
│       ├── compact-mode.png
│       ├── details-control-tab.png
│       ├── details-state-tab.png
│       └── details-device-settings-tab.png
└── pyproject.toml

tests/
├── unit/
│   ├── test_parser.py
│   ├── test_state_store.py
│   └── test_settings_repository.py
├── integration/
│   ├── test_ws_to_serial_flow.py
│   ├── test_external_ws_mirror.py
│   └── test_dual_mode_shadow_view.py
└── contract/
    └── test_ws_contract.py
```

**Structure Decision**: Single Python project with internal module boundaries. This keeps
desktop packaging and localhost serving in one runtime while preserving clean seams for
protocol parsing, state management, serial transport, and WebSocket translation.

## Complexity Tracking

No constitution violations requiring justification at planning stage.
