from __future__ import annotations

from dataclasses import dataclass

from app.state.models import ChannelName


@dataclass(slots=True)
class ParsedCommand:
    channel: ChannelName
    action: str
    args: list[str]


class CommandParseError(ValueError):
    pass


def parse_raw_command(raw: str) -> ParsedCommand:
    """Parse commands like: A:SET RGB 255 100 0."""
    text = raw.strip()
    if ":" not in text:
        raise CommandParseError("Command must include channel prefix like A: or B:")
    prefix, rest = text.split(":", 1)
    prefix = prefix.strip().upper()
    if prefix not in {"A", "B"}:
        raise CommandParseError("Channel must be A or B")
    parts = [part for part in rest.strip().split(" ") if part]
    if not parts:
        raise CommandParseError("Missing command action")
    return ParsedCommand(
        channel=ChannelName(prefix),
        action=parts[0].upper(),
        args=[arg.upper() for arg in parts[1:]],
    )
