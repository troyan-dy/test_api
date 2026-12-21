import asyncio
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

import app as test_api_app

HTTP_OK = 200
HTTP_NOT_FOUND = 404
SAMPLE_NUMBER = 5


def test_root_returns_shifted_number(monkeypatch) -> None:
    monkeypatch.setattr(asyncio, "sleep", AsyncMock())
    client = TestClient(test_api_app.app)

    response = client.get(f"/test_api/{SAMPLE_NUMBER}")

    assert response.status_code == HTTP_OK
    assert response.json() == SAMPLE_NUMBER << test_api_app.NUMBER


def test_root_zero_input(monkeypatch) -> None:
    monkeypatch.setattr(asyncio, "sleep", AsyncMock())
    client = TestClient(test_api_app.app)

    response = client.get("/test_api/0")

    assert response.status_code == HTTP_OK
    assert response.json() == 0


def test_root_rejects_non_integer() -> None:
    client = TestClient(test_api_app.app)

    response = client.get("/test_api/not-a-number")

    assert response.status_code == HTTP_NOT_FOUND
