# Feature Specification: BrightLight LED Emulator

**Feature Branch**: `001-brightlight-led-emulator`  
**Created**: 2026-04-15  
**Status**: Draft  
**Input**: User description: "Build a BrightLight LED emulator from Brightlight-LED controller_v1.3 Deutsch.pdf with compact/details UI, channel A/B compatibility, shared runtime state, dual emulator/device modes, persistent settings, desktop packaging for macOS and Windows, and localhost web access."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Operate Two Lamp Channels in Compact Mode (Priority: P1)

As an operator, I can open the app in compact mode and control channels A and B using large visual lamp controls so I can quickly emulate expected lamp behavior.

**Why this priority**: Compact operation is the MVP path and the main value of the emulator for rapid testing and demos.

**Independent Test**: Launch the app, interact with channel A/B controls in compact mode, and confirm that visible lamp state and exposed status reflect each action.

**Acceptance Scenarios**:

1. **Given** compact mode is open, **When** the operator updates channel A or B, **Then** the lamp visuals and channel states update to match the requested values.
2. **Given** compact mode is open, **When** the operator selects Open Details, **Then** the app transitions to details mode without losing current lamp state.

---

### User Story 2 - Inspect and Control via Details Tabs (Priority: P1)

As an operator, I can use Control, State, and Device Settings tabs to send commands, inspect live state, and configure runtime behavior.

**Why this priority**: The details view is required to validate protocol behavior, troubleshoot state, and configure integration options.

**Independent Test**: In details mode, use the Control tab to send commands, verify State tab refreshes every second, and confirm Device Settings updates active runtime behavior.

**Acceptance Scenarios**:

1. **Given** details mode is open on Control tab, **When** the operator sends a color-helper action or raw command, **Then** the command is applied and reflected in the live state.
2. **Given** details mode is open on State tab, **When** no manual refresh action is taken, **Then** state data refreshes automatically at 1-second intervals.
3. **Given** details mode is open on Device Settings tab, **When** settings are changed and saved, **Then** the new settings are used by subsequent runtime operations.

---

### User Story 3 - Integrate Through API and External Source Modes (Priority: P2)

As an integrator, I can connect through the WebSocket API (including external source mode) to drive state changes and observe status while the UI remains an accurate shadow view.

**Why this priority**: Integration compatibility with existing services is essential for real test environments and automation.

**Independent Test**: Connect a client, exercise state/control/status API actions, switch to external source mode, and verify local UI mirrors remote state.

**Acceptance Scenarios**:

1. **Given** API mode is active, **When** a client sends state-change requests, **Then** shared runtime state and UI reflect the same resulting values.
2. **Given** external source mode is configured, **When** the app connects to the external endpoint with configured client identity values, **Then** incoming remote updates are mirrored in local state and UI.

---

### User Story 4 - Run in Emulator and Real Device Modes with Persistent Setup (Priority: P3)

As a test engineer, I can switch between emulator mode and real device mode, keep settings across restarts, and continue using the same UI as a shadow/control console.

**Why this priority**: This enables practical transition from simulation to hardware validation without changing workflows.

**Independent Test**: Configure device mode and serial settings, restart the app, and verify persisted settings and consistent shadow behavior in both runtime modes.

**Acceptance Scenarios**:

1. **Given** emulator mode is selected, **When** commands are sent, **Then** the simulated state updates and remains observable in both compact and details views.
2. **Given** real device mode is selected and serial settings are valid, **When** commands are sent, **Then** the UI shows reflected device/shadow state rather than diverging local state.
3. **Given** settings were saved before app close, **When** the app is reopened, **Then** previous settings and default startup window behavior are restored.

### Edge Cases

- What happens when only one channel receives updates while the other is disconnected or idle?
- How does the system handle invalid, partial, or unsupported raw commands?
- What happens when external source mode cannot connect or drops mid-session?
- How is state conflict handled when UI actions and inbound integration updates occur nearly simultaneously?
- What happens if serial settings are invalid for the selected runtime mode?
- How does the app recover if persisted settings are corrupted or unreadable?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST emulate BrightLight protocol-compatible behavior for channels A and B.
- **FR-002**: System MUST provide compact mode as the default startup view with two large lamp circles and an Open Details action.
- **FR-003**: System MUST provide details mode with exactly three tabs: Control, State, and Device Settings.
- **FR-004**: System MUST provide a Control tab with a color helper and raw command input, with Send action on the same line as raw input.
- **FR-005**: System MUST provide a State tab that auto-refreshes rendered JSON state every 1 second.
- **FR-006**: System MUST provide Device Settings fields for runtime mode (emulator or device), serial settings, WebSocket source mode (embedded or external), external URL, x-client-id, and x-client-type.
- **FR-007**: System MUST default `x-client-id` to `ms-lamp-service` when no explicit value is provided.
- **FR-008**: System MUST keep one shared runtime state model used by UI and API operations.
- **FR-009**: System MUST expose API actions for set_state, set_color, command passthrough, and status.
- **FR-010**: System MUST apply WebSocket API requests through the same command/state rules used by serial communication behavior.
- **FR-011**: System MUST support external source mode that connects to an existing endpoint, sends configured client identity values, and mirrors remote state into local shadow UI/state.
- **FR-012**: System MUST support dual runtime behavior where emulator mode and real device mode can be selected while UI remains a shadow view.
- **FR-013**: System MUST persist settings across app restarts using stable writable OS-specific runtime paths.
- **FR-014**: System MUST offer desktop startup defaults of compact mode with always-on-top behavior and expandable details view.
- **FR-015**: System MUST be usable both as a desktop app (macOS and Windows) and as a localhost-openable web page.
- **FR-016**: System MUST use provided screenshot references as acceptance baseline for compact and details UI structure.

### Key Entities *(include if feature involves data)*

- **Channel State**: Represents current lamp state per channel (A/B), including color-related values, power/active status, and last update metadata.
- **Shared Runtime State**: Canonical in-memory state consumed by UI rendering, command processing, status reporting, and integration updates.
- **Command Request**: User or integration command input, including source, payload, validation status, and execution outcome.
- **Device Settings Profile**: Persisted runtime configuration containing operation mode, serial settings, source mode, external URL, and client identity values.
- **Connection Session**: Active integration session metadata including source mode, connectivity status, and synchronization timestamps.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of tested channel A/B control actions in compact mode result in matching visible lamp state and reported status.
- **SC-002**: In a 30-minute run, state view auto-refresh intervals remain within 1.0s +/- 0.2s for at least 99% of updates.
- **SC-003**: At least 95% of valid integration requests across set_state, set_color, command passthrough, and status complete successfully with mirrored UI/state updates.
- **SC-004**: After restart, previously saved settings are restored correctly in at least 99 out of 100 startup trials on each supported desktop platform.
- **SC-005**: Operator can switch from compact to details mode and perform a complete channel update workflow in under 20 seconds.

## Assumptions

- The BrightLight protocol definition in `Brightlight-LED controller_v1.3 Deutsch.pdf` is the source of truth for compatible behavior.
- The provided UI screenshots define the expected layout and interaction baseline for compact and details modes.
- The same user can act as operator and integrator in this feature scope; role-based permissions are out of scope.
- Required external endpoints are reachable from the runtime environment when external source mode is enabled.
- Secure transport, certificate management, and enterprise auth beyond client identity headers are outside the initial scope.
