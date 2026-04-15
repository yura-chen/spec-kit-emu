from __future__ import annotations


def test_ws_command_and_http_status(client) -> None:
    with client.websocket_connect("/ws") as ws:
        ws.send_json(
            {
                "request_id": "cmd-1",
                "action": "command",
                "channel": "A",
                "payload": {"raw": "A:SET RGB 1 2 3"},
            }
        )
        response = ws.receive_json()
        assert response["ok"] is True

    status = client.get("/api/status")
    assert status.status_code == 200
    assert status.json()["ok"] is True
