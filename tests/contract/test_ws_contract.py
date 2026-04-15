from __future__ import annotations


def test_websocket_success_envelope_shape(client) -> None:
    with client.websocket_connect("/ws") as ws:
        ws.send_json(
            {
                "request_id": "contract-1",
                "action": "status",
                "channel": "A",
                "payload": {},
            }
        )
        response = ws.receive_json()
        assert response["request_id"] == "contract-1"
        assert response["ok"] is True
        assert "state" in response
