# Tasks: BrightLight LED Emulator

**Input**: Design documents from `/specs/001-brightlight-led-emulator/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are required for this feature because the constitution mandates test-first behavior for emulator safety.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and baseline tooling

- [X] T001 Create Python project manifest and script entrypoints in `pyproject.toml`
- [X] T002 Create source directory skeleton from plan in `src/app/` and `src/assets/ui/`
- [X] T003 [P] Configure lint and format tooling in `pyproject.toml`
- [X] T004 [P] Configure pytest and async test settings in `pyproject.toml` and `tests/conftest.py`
- [X] T005 [P] Add desktop build spec placeholders in `packaging/brightlight-macos.spec` and `packaging/brightlight-windows.spec`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Implement shared state models and enums in `src/app/state/models.py`
- [X] T007 Implement serialized runtime state store in `src/app/state/store.py`
- [X] T008 Implement protocol command parser and validation in `src/app/protocol/parser.py`
- [X] T009 Implement command translation layer (WS/UI -> protocol engine) in `src/app/protocol/translator.py`
- [X] T010 Implement serial manager abstraction for emulator/device mode in `src/app/serial/manager.py`
- [X] T011 Implement settings model and validation rules in `src/app/settings/model.py`
- [X] T012 Implement settings repository with platformdirs persistence in `src/app/settings/repository.py`
- [X] T013 Implement structured logging and error record helpers in `src/app/lib/logging.py` and `src/app/lib/errors.py`
- [X] T014 Implement app bootstrap wiring for state/settings/serial services in `src/app/main.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Operate Two Lamp Channels in Compact Mode (Priority: P1) 🎯 MVP

**Goal**: Deliver default compact UI with two large lamp circles for channels A/B and synchronized state updates.

**Independent Test**: Start app, use compact controls for A/B, and verify lamp visuals and status snapshot update correctly.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T015 [P] [US1] Add unit tests for channel state transitions in `tests/unit/test_state_store.py`
- [X] T016 [P] [US1] Add integration test for compact controls updating shared state in `tests/integration/test_compact_mode_controls.py`

### Implementation for User Story 1

- [X] T017 [P] [US1] Implement compact mode HTML layout with A/B lamp circles and details trigger in `src/assets/ui/index.html`
- [X] T018 [P] [US1] Implement compact mode styles matching reference baseline in `src/assets/ui/styles.css`
- [X] T019 [US1] Implement compact mode interaction handlers in `src/assets/ui/app.js`
- [X] T020 [US1] Implement UI asset serving route in `src/app/api/routes_ui.py`
- [X] T021 [US1] Implement compact-mode command endpoint bindings in `src/app/api/ws_server.py`
- [X] T022 [US1] Connect compact-mode UI events to shared state updates in `src/app/state/sync.py`

**Checkpoint**: User Story 1 is fully functional and testable independently

---

## Phase 4: User Story 2 - Inspect and Control via Details Tabs (Priority: P1)

**Goal**: Deliver details mode with Control, State, and Device Settings tabs using shared runtime state.

**Independent Test**: Open details mode, send raw/color commands, observe 1-second JSON state refresh, and save settings through Device Settings.

### Tests for User Story 2 ⚠️

- [X] T023 [P] [US2] Add integration test for Control tab color helper and raw send in `tests/integration/test_details_control_tab.py`
- [X] T024 [P] [US2] Add integration test for State tab auto-refresh cadence in `tests/integration/test_details_state_refresh.py`
- [X] T025 [P] [US2] Add integration test for Device Settings save/reload behavior in `tests/integration/test_device_settings_tab.py`

### Implementation for User Story 2

- [X] T026 [P] [US2] Implement details tab markup (Control/State/Device Settings) in `src/assets/ui/index.html`
- [X] T027 [P] [US2] Implement details mode tab styling in `src/assets/ui/styles.css`
- [X] T028 [US2] Implement Control tab logic (color helper + raw input + same-line Send) in `src/assets/ui/app.js`
- [X] T029 [US2] Implement State tab 1-second polling and JSON rendering in `src/assets/ui/app.js`
- [X] T030 [US2] Implement Device Settings form binding and validation in `src/assets/ui/app.js`
- [X] T031 [US2] Implement settings read/write API handlers in `src/app/api/routes_ui.py`
- [X] T032 [US2] Implement state snapshot endpoint for polling in `src/app/api/routes_ui.py`

**Checkpoint**: User Stories 1 and 2 both work independently

---

## Phase 5: User Story 3 - Integrate Through API and External Source Modes (Priority: P2)

**Goal**: Provide WS actions (`set_state`, `set_color`, `command`, `status`) and external source mirroring into local shadow state/UI.

**Independent Test**: Connect WS client, execute all actions, enable external mode with headers, and verify mirrored updates in local UI/state.

### Tests for User Story 3 ⚠️

- [X] T033 [P] [US3] Add contract tests for WS action envelope against schema in `tests/contract/test_ws_contract.py`
- [X] T034 [P] [US3] Add integration test for WS set_state/set_color flows in `tests/integration/test_ws_to_serial_flow.py`
- [X] T035 [P] [US3] Add integration test for command passthrough and status in `tests/integration/test_ws_command_status.py`
- [X] T036 [P] [US3] Add integration test for external WS mirror updates in `tests/integration/test_external_ws_mirror.py`

### Implementation for User Story 3

- [X] T037 [US3] Implement WS action dispatcher and handlers in `src/app/api/ws_server.py`
- [X] T038 [US3] Implement WS-to-protocol translation using serial logic in `src/app/protocol/translator.py`
- [X] T039 [US3] Implement external source connection client with identity headers in `src/app/api/external_ws_client.py`
- [X] T040 [US3] Implement mirror event application into shared state in `src/app/state/sync.py`
- [X] T041 [US3] Implement status payload serializer aligned with contract in `src/app/api/ws_server.py`

**Checkpoint**: User Stories 1, 2, and 3 are independently functional

---

## Phase 6: User Story 4 - Run in Emulator and Real Device Modes with Persistent Setup (Priority: P3)

**Goal**: Support dual runtime modes with persistent settings and desktop defaults (compact + always-on-top + expandable details).

**Independent Test**: Switch emulator/device modes, restart app, and verify persisted settings and consistent shadow UI behavior.

### Tests for User Story 4 ⚠️

- [X] T042 [P] [US4] Add integration test for emulator/device mode switching in `tests/integration/test_dual_mode_shadow_view.py`
- [X] T043 [P] [US4] Add unit tests for settings repository persistence and recovery in `tests/unit/test_settings_repository.py`
- [X] T044 [P] [US4] Add integration test for startup defaults in desktop shell in `tests/integration/test_desktop_startup_defaults.py`

### Implementation for User Story 4

- [X] T045 [US4] Implement runtime mode switch orchestration in `src/app/serial/manager.py`
- [X] T046 [US4] Implement startup load/apply settings flow in `src/app/main.py`
- [X] T047 [US4] Implement desktop launcher and window always-on-top default in `src/app/desktop/launcher.py` and `src/app/desktop/window.py`
- [X] T048 [US4] Implement persistence migration/error fallback behavior in `src/app/settings/repository.py`
- [X] T049 [US4] Implement UI shadow indicators for active source/mode in `src/assets/ui/app.js`

**Checkpoint**: All user stories are independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T050 [P] Update architecture and operator documentation in `README.md` and `docs/quickstart.md`
- [X] T051 Run full test suite and capture baseline results in `docs/test-report.md`
- [X] T052 [P] Add protocol fixture vectors from PDF examples in `tests/fixtures/protocol_vectors.json`
- [X] T053 Harden error messaging and recovery UX in `src/assets/ui/app.js` and `src/app/lib/errors.py`
- [X] T054 Verify PyInstaller packaging flow on macOS and Windows specs in `packaging/brightlight-macos.spec` and `packaging/brightlight-windows.spec`
- [X] T055 Run quickstart validation and adjust commands in `specs/001-brightlight-led-emulator/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: Depend on Foundational completion
  - User Story 1 and User Story 2 can run in parallel after Phase 2
  - User Story 3 depends on foundational WS/protocol readiness and can run parallel with late US2 work
  - User Story 4 depends on core mode-switch infrastructure and follows US3 integration wiring
- **Polish (Phase 7)**: Depends on all target user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Starts after Foundational; no dependency on other stories
- **User Story 2 (P1)**: Starts after Foundational; reuses shared state and settings APIs
- **User Story 3 (P2)**: Starts after Foundational; integrates with WS/API and shared state
- **User Story 4 (P3)**: Starts after Foundational; depends on mode and integration behavior defined in US3

### Within Each User Story

- Tests MUST be written and fail before implementation
- UI contract and schema tests before endpoint finalization
- Core implementation before integration and polish
- Story checkpoint validation before starting the next priority tier

### Parallel Opportunities

- Setup tasks `T003`, `T004`, and `T005` run in parallel
- Foundational tasks `T006` + `T008` + `T011` can be split across developers
- US1 UI files (`T017`, `T018`) run in parallel
- US2 test tasks (`T023`-`T025`) run in parallel
- US3 contract/integration tests (`T033`-`T036`) run in parallel
- US4 test tasks (`T042`-`T044`) run in parallel
- Polish docs/fixtures/packaging tasks (`T050`, `T052`, `T054`) run in parallel

---

## Parallel Example: User Story 3

```bash
# Launch WS-focused tests in parallel:
Task: "T033 [US3] tests/contract/test_ws_contract.py"
Task: "T034 [US3] tests/integration/test_ws_to_serial_flow.py"
Task: "T036 [US3] tests/integration/test_external_ws_mirror.py"

# Launch implementation tasks touching different files:
Task: "T039 [US3] src/app/api/external_ws_client.py"
Task: "T040 [US3] src/app/state/sync.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE** compact mode A/B flow as MVP

### Incremental Delivery

1. Setup + Foundational
2. Deliver US1 (compact mode)
3. Deliver US2 (details tabs)
4. Deliver US3 (integration + external mirror)
5. Deliver US4 (dual mode + desktop persistence)
6. Finish Polish for packaging and docs

### Parallel Team Strategy

1. Engineer A: protocol/state core + WS integration
2. Engineer B: UI compact/details implementation
3. Engineer C: settings persistence + desktop packaging
4. Pair on integration checkpoints at end of each story phase

---

## Notes

- [P] tasks indicate independent files and no blocking dependency
- [USx] labels map each task to a specific user story
- Every task includes explicit file paths for direct execution
- Use red-green-refactor flow for all test tasks
