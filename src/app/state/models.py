from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field, field_validator


class ChannelName(str, Enum):
    A = "A"
    B = "B"


class EventSource(str, Enum):
    UI = "ui"
    WS = "ws"
    SERIAL = "serial"
    EXTERNAL = "external_mirror"


class RuntimeMode(str, Enum):
    EMULATOR = "emulator"
    DEVICE = "device"


class ConnectionStatus(str, Enum):
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    ERROR = "error"


class RgbColor(BaseModel):
    r: int = Field(ge=0, le=255)
    g: int = Field(ge=0, le=255)
    b: int = Field(ge=0, le=255)


class ChannelState(BaseModel):
    channel: ChannelName
    power: bool = True
    rgb: RgbColor = Field(default_factory=lambda: RgbColor(r=255, g=255, b=255))
    brightness: int = Field(default=100, ge=0, le=100)
    mode: str = "static"
    effect: str | None = None
    last_command: str = "INIT"
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    source: EventSource = EventSource.UI


class SerialSettings(BaseModel):
    port: str = "loop://"
    baud_rate: int = 115200
    parity: str = "none"
    stop_bits: str = "1"
    data_bits: str = "8"


class UiSettings(BaseModel):
    default_mode: str = "compact"
    always_on_top: bool = True
    window_bounds: dict[str, int] | None = None


class DeviceSettingsProfile(BaseModel):
    runtime_mode: RuntimeMode = RuntimeMode.EMULATOR
    serial: SerialSettings = Field(default_factory=SerialSettings)
    ws_source: str = "embedded"
    external_ws_url: str | None = None
    x_client_id: str = "ms-lamp-service"
    x_client_type: str = "desktop-emulator"
    ui: UiSettings = Field(default_factory=UiSettings)

    @field_validator("x_client_id")
    @classmethod
    def ensure_client_id(cls, value: str) -> str:
        return value or "ms-lamp-service"


class ConnectionSession(BaseModel):
    source_mode: str = "embedded"
    status: ConnectionStatus = ConnectionStatus.DISCONNECTED
    endpoint: str | None = None
    connected_at: datetime | None = None
    last_message_at: datetime | None = None
    last_sync_version: int | None = None


class ErrorRecord(BaseModel):
    code: str
    message: str
    component: str
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    recoverable: bool = True


class RuntimeState(BaseModel):
    version: int = 0
    channels: dict[ChannelName, ChannelState] = Field(
        default_factory=lambda: {
            ChannelName.A: ChannelState(channel=ChannelName.A),
            ChannelName.B: ChannelState(channel=ChannelName.B),
        }
    )
    connection: ConnectionSession = Field(default_factory=ConnectionSession)
    settings: DeviceSettingsProfile = Field(default_factory=DeviceSettingsProfile)
    last_error: ErrorRecord | None = None


class CommandEnvelope(BaseModel):
    request_id: str
    action: str
    payload: dict[str, Any] = Field(default_factory=dict)
    channel: ChannelName | None = None
    source: EventSource = EventSource.WS
