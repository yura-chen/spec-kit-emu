# Data Model: BrightLight LED Emulator

## 1) ChannelState

Represents the current computed state of a single lamp channel (`A` or `B`).

### Fields

- `channel`: enum (`A`, `B`)
- `power`: boolean
- `rgb`: object `{r: int, g: int, b: int}` with 0-255 bounds
- `brightness`: int (0-100)
- `mode`: enum (`static`, `fade`, `effect`)
- `effect`: optional string
- `last_command`: string
- `updated_at`: ISO-8601 timestamp
- `source`: enum (`ui`, `ws`, `serial`, `external_mirror`)

### Validation Rules

- `channel` MUST be unique per state snapshot.
- `rgb` values MUST stay in byte range.
- `brightness` MUST stay in 0-100.
- If `power = false`, renderer still retains last color values for restoration.

### State Transitions

- `set_color` -> updates `rgb`, sets `power = true`.
- `set_state` -> applies partial/full fields atomically.
- Raw `command` -> parsed to normalized transition event before applying.

## 2) RuntimeState

Canonical application state shared by UI, WebSocket API, and transport adapters.

### Fields

- `channels`: map (`A` -> `ChannelState`, `B` -> `ChannelState`)
- `connection`: `ConnectionSession`
- `settings`: `DeviceSettingsProfile`
- `last_error`: optional `ErrorRecord`
- `version`: integer monotonic increment on each successful mutation

### Validation Rules

- Mutations are serialized (single writer queue).
- Reads expose immutable snapshot + `version`.

## 3) DeviceSettingsProfile

Persisted runtime configuration loaded at startup and editable via Device Settings tab.

### Fields

- `runtime_mode`: enum (`emulator`, `device`)
- `serial`: object
  - `port`: string
  - `baud_rate`: int
  - `parity`: enum (`none`, `even`, `odd`)
  - `stop_bits`: enum (`1`, `2`)
  - `data_bits`: enum (`7`, `8`)
- `ws_source`: enum (`embedded`, `external`)
- `external_ws_url`: optional string (required when `ws_source = external`)
- `x_client_id`: string (default `ms-lamp-service`)
- `x_client_type`: string
- `ui`: object
  - `default_mode`: enum (`compact`, `details`)
  - `always_on_top`: boolean
  - `window_bounds`: optional object `{x, y, width, height}`

### Validation Rules

- `external_ws_url` MUST be non-empty and URL-valid in external mode.
- `x_client_id` defaults to `ms-lamp-service` on missing/blank.
- Serial settings MUST pass compatibility checks before entering device mode.

## 4) ConnectionSession

Tracks current integration connectivity and mirror session metadata.

### Fields

- `source_mode`: enum (`embedded`, `external`)
- `status`: enum (`disconnected`, `connecting`, `connected`, `error`)
- `endpoint`: optional string
- `connected_at`: optional timestamp
- `last_message_at`: optional timestamp
- `last_sync_version`: optional integer

### Transition Rules

- Switching source mode resets transport and enters `connecting`.
- External disconnect transitions to `error` with retained local shadow state.
- Recovery path retries and transitions to `connected` on success.

## 5) CommandEnvelope

Normalized inbound command request from UI, WS API, or external mirror feed.

### Fields

- `request_id`: string
- `action`: enum (`set_state`, `set_color`, `command`, `status`)
- `payload`: object
- `channel`: optional enum (`A`, `B`)
- `source`: enum (`ui`, `ws`, `serial`, `external_mirror`)
- `received_at`: timestamp

### Validation Rules

- `status` action requires empty/minimal payload.
- `set_color` requires channel + color payload.
- `command` requires raw command string payload.

## 6) ErrorRecord

Tracks recoverable and user-visible errors for diagnostics.

### Fields

- `code`: string
- `message`: string
- `component`: enum (`ui`, `ws`, `serial`, `settings`, `protocol`)
- `occurred_at`: timestamp
- `recoverable`: boolean
