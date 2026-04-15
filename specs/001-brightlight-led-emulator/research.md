# Research: BrightLight LED Emulator

## Decision 1: Use FastAPI + WebSocket endpoint as integration surface

- **Decision**: Implement a local FastAPI app that serves both static UI assets and
  WebSocket API endpoints (`set_state`, `set_color`, `command`, `status`).
- **Rationale**: One runtime simplifies shared state, localhost serving, and desktop
  embedding while keeping async handling straightforward.
- **Alternatives considered**:
  - Pure `websockets` server + custom HTTP static server: less cohesive routing and more
    boilerplate.
  - Qt/Tk-only native UI: harder to reuse as localhost web page and less aligned with
    screenshot-driven HTML assets requirement.

## Decision 2: Keep WebSocket as a translation layer over serial command engine

- **Decision**: Normalize all inbound WebSocket actions into internal protocol commands
  handled by the serial/emulator command service.
- **Rationale**: Enforces FR-010 and avoids divergent logic paths between API and serial
  command handling.
- **Alternatives considered**:
  - Separate direct state mutation for WebSocket path: faster to build but violates
    protocol consistency and increases regression risk.

## Decision 3: Shared runtime state via an event-serialized store

- **Decision**: Use a single in-memory state store with an async queue for writes and
  snapshot reads for UI/API polling.
- **Rationale**: Prevents race conditions when UI commands, serial updates, and external
  mirror updates happen concurrently.
- **Alternatives considered**:
  - Per-subsystem state copies + sync workers: higher complexity and risk of shadow drift.

## Decision 4: Desktop strategy with PyInstaller wrappers on top of local server

- **Decision**: Ship a desktop launcher that starts local server and opens an app window
  (always-on-top compact by default) plus browser fallback mode.
- **Rationale**: Satisfies desktop and localhost requirements without duplicating UI
  stacks.
- **Alternatives considered**:
  - Electron/Tauri shell: larger footprint and extra toolchain not needed for v1.
  - Browser-only deployment: does not satisfy desktop packaging requirement.

## Decision 5: Settings persistence with `platformdirs`

- **Decision**: Persist device and UI settings to an atomic JSON file in
  OS-specific application data directory (`platformdirs.user_data_dir`).
- **Rationale**: Stable writable location on macOS and Windows, supports FR-013.
- **Alternatives considered**:
  - Store in repo-relative file: not stable for packaged apps.
  - Registry-only on Windows + plist-only on macOS: inconsistent cross-platform behavior.

## Decision 6: External WebSocket mirror behavior

- **Decision**: In external mode, client connects outbound with headers
  `x-client-id` and `x-client-type`, ingests remote state/status, and updates local
  state as read-only mirror events.
- **Rationale**: Delivers shadow-view semantics while preserving local diagnostics and UI
  continuity.
- **Alternatives considered**:
  - Bi-directional write-through by default: raises conflict risk and unclear ownership.

## Decision 7: Testing strategy and fidelity validation

- **Decision**: Test-first with unit tests for parser/state, contract tests for WS
  message schema, and integration tests for WS->serial->state and dual mode.
- **Rationale**: Aligns with constitution and captures highest-risk regressions.
- **Alternatives considered**:
  - Integration-only testing: slower feedback and weaker root-cause isolation.

## Clarification Resolution Summary

All technical context unknowns are resolved:
- Language/runtime: Python 3.11+
- UI delivery: HTML assets served locally and packaged for desktop
- Integration contract: WebSocket action envelope with typed payloads
- Persistence path: OS-specific app data directory
- Synchronization model: single shared store with serialized event handling
