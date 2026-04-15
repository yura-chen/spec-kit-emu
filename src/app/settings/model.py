from __future__ import annotations

from pydantic import BaseModel, field_validator

from app.state.models import DeviceSettingsProfile


class SettingsPayload(BaseModel):
    settings: DeviceSettingsProfile

    @field_validator("settings")
    @classmethod
    def external_requires_url(cls, value: DeviceSettingsProfile) -> DeviceSettingsProfile:
        if value.ws_source == "external" and not value.external_ws_url:
            raise ValueError("external_ws_url is required for external ws_source")
        return value
