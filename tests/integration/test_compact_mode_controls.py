from __future__ import annotations


def test_compact_state_updates_via_websocket(client) -> None:
    with client.websocket_connect("/ws") as ws:
        ws.send_json(
            {
                "request_id": "1",
                "action": "set_state",
                "channel": "A",
                "payload": {"power": True, "brightness": 55},
            }
        )
        response = ws.receive_json()
        assert response["ok"] is True

    state = client.get("/api/state").json()
    assert state["channels"]["A"]["brightness"] == 55
