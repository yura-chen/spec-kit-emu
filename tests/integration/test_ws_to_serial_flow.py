from __future__ import annotations


def test_ws_set_state_updates_store(client) -> None:
    with client.websocket_connect("/ws") as ws:
        ws.send_json(
            {
                "request_id": "w1",
                "action": "set_state",
                "channel": "B",
                "payload": {"power": True, "brightness": 90},
            }
        )
        response = ws.receive_json()
        assert response["ok"] is True
        assert response["state"]["channels"]["B"]["brightness"] == 90
