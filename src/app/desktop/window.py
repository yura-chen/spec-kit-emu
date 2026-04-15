from __future__ import annotations

import tkinter as tk
import webbrowser


def launch_window(url: str, always_on_top: bool = True) -> None:
    root = tk.Tk()
    root.title("BrightLight LED Emulator")
    root.geometry("430x220")
    root.attributes("-topmost", always_on_top)

    label = tk.Label(
        root,
        text="BrightLight emulator running.\nOpen UI in browser or keep this shell visible.",
        padx=20,
        pady=20,
    )
    label.pack()

    def _open() -> None:
        webbrowser.open(url)

    button = tk.Button(root, text="Open Details UI", command=_open, padx=16, pady=8)
    button.pack()
    _open()
    root.mainloop()
