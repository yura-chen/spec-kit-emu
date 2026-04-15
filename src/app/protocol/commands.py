from __future__ import annotations


def build_set_rgb(channel: str, r: int, g: int, b: int) -> str:
    return f"{channel}:SET RGB {r} {g} {b}"
