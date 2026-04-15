# Operator Quickstart

1. Install dependencies and run the app:
   - `pip install -e ".[dev]"`
   - `python -m app.main --host 127.0.0.1 --port 8765`
2. Default view is compact mode with two lamp circles (A/B).
3. Click **Open Details** for:
   - **Control** tab: color helper + raw command input with same-line Send
   - **State** tab: JSON state auto-refresh every second
   - **Device Settings** tab: mode, serial, WS source, and client headers
4. Save settings and restart to verify persistence.
5. Use desktop launcher:
   - `python -m app.desktop.launcher`
