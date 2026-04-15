from __future__ import annotations


def test_settings_save_and_load(client) -> None:
    payload = {
        "settings": {
            "runtime_mode": "emulator",
            "serial": {
                "port": "loop://",
                "baud_rate": 115200,
                "parity": "none",
                "stop_bits": "1",
                "data_bits": "8",
            },
            "ws_source": "embedded",
            "external_ws_url": None,
            "x_client_id": "ms-lamp-service",
            "x_client_type": "pytest",
            "ui": {"default_mode": "compact", "always_on_top": True},
        }
    }
    response = client.post("/api/settings", json=payload)
    assert response.status_code == 200
    loaded = client.get("/api/settings").json()
    assert loaded["x_client_type"] == "pytest"
