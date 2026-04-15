# WebSocket Contract: BrightLight Emulator

## Endpoint

- Local embedded mode: `ws://127.0.0.1:<port>/ws`
- External mirror mode: outbound client connection to configured external URL

## Headers

For external mirror mode outbound connection:

- `x-client-id`: defaults to `ms-lamp-service` when unset
- `x-client-type`: caller-defined client type

## Message Envelope

All client requests and server responses use JSON.

### Request

```json
{
  "request_id": "string-uuid-or-client-id",
  "action": "set_state | set_color | command | status",
  "channel": "A | B",
  "payload": {}
}
```

### Success Response

```json
{
  "request_id": "string",
  "ok": true,
  "action": "set_state | set_color | command | status",
  "state_version": 42,
  "state": {}
}
```

### Error Response

```json
{
  "request_id": "string",
  "ok": false,
  "error": {
    "code": "INVALID_COMMAND",
    "message": "Human readable details"
  }
}
```

## Actions

### `set_state`

Updates channel state atomically.

Payload:

```json
{
  "power": true,
  "brightness": 80,
  "rgb": { "r": 255, "g": 120, "b": 64 },
  "mode": "static"
}
```

### `set_color`

Convenience action for color updates on one channel.

Payload:

```json
{
  "rgb": { "r": 10, "g": 220, "b": 140 },
  "brightness": 75
}
```

### `command`

Raw command passthrough; translated by serial/protocol engine.

Payload:

```json
{
  "raw": "A:SET RGB 255 100 0"
}
```

### `status`

Returns full shared runtime snapshot and connection metadata.

Payload:

```json
{}
```

## Server Push Events

The server MAY push asynchronous updates:

- `state_changed`: state mutation completed
- `connection_changed`: external/serial connection status changed
- `error`: recoverable runtime error reported

Example:

```json
{
  "event": "state_changed",
  "state_version": 43,
  "state": {}
}
```
