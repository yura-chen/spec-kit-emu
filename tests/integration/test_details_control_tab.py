from __future__ import annotations


def test_details_control_set_color(client) -> None:
    with client.websocket_connect("/ws") as ws:
        ws.send_json(
            {
                "request_id": "c1",
                "action": "set_color",
                "channel": "B",
                "payload": {"rgb": {"r": 10, "g": 20, "b": 30}, "brightness": 80},
            }
        )
        response = ws.receive_json()
        assert response["ok"] is True

    state = client.get("/api/state").json()
    assert state["channels"]["B"]["rgb"]["g"] == 20
