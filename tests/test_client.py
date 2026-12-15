"""Tests for the high-level BaleClient."""

import httpx
import pytest

from bale_pv_connector import BaleClient
from bale_pv_connector.exceptions import BaleAuthError, BaleConnectionError
from bale_pv_connector.protobuf_wire import ProtobufMessage, grpc_web_frame


def test_client_requires_auth_before_connect() -> None:
    client = BaleClient()
    with pytest.raises(BaleConnectionError):
        # cannot connect before JWT is set
        import asyncio
        asyncio.run(client.connect())


def test_validate_code_without_transaction_hash_raises() -> None:
    client = BaleClient()
    with pytest.raises(BaleAuthError):
        import asyncio
        asyncio.run(client.validate_code("123456"))


def test_jwt_token_property_when_initialized() -> None:
    client = BaleClient(jwt_token="eyJ...")
    assert client.jwt_token == "eyJ..."


@pytest.mark.asyncio
async def test_get_dialogs_raises_when_not_authenticated(monkeypatch) -> None:
    client = BaleClient()
    with pytest.raises(BaleConnectionError):
        await client.get_dialogs()


@pytest.mark.asyncio
async def test_start_phone_auth_sends_current_compatibility_headers() -> None:
    requests = []

    def respond(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        message = ProtobufMessage().add_string(1, "mock-transaction")
        return httpx.Response(200, content=grpc_web_frame(message.serialize()))

    client = BaleClient()
    await client._auth_client._client.aclose()
    client._auth_client._client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
    try:
        await client.start_phone_auth("990000000000")
    finally:
        await client._auth_client._client.aclose()

    headers = requests[0].headers
    assert headers["app_version"] == "193962"
    assert headers["mt_app_version"] == "193962"
    assert headers["browser_version"] == "159.0.0.0"
    assert headers["mt_browser_version"] == "159.0.0.0"


def test_websocket_uses_current_compatibility_metadata() -> None:
    client = BaleClient(jwt_token="mock-token")
    websocket = client._messaging_client.ws

    assert websocket.metadata["app_version"] == "193962"
    assert websocket.metadata["mt_app_version"] == "193962"
    assert websocket.metadata["browser_version"] == "159.0.0.0"
    assert websocket.metadata["mt_browser_version"] == "159.0.0.0"
    assert "Chrome/159.0.0.0" in websocket._build_headers()["User-Agent"]
