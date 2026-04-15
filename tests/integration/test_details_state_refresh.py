from __future__ import annotations


def test_state_endpoint_returns_json_snapshot(client) -> None:
    response = client.get("/api/state")
    assert response.status_code == 200
    payload = response.json()
    assert "channels" in payload
    assert "A" in payload["channels"]
