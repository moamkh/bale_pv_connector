"""Shared asynchronous base class for Bale WebSocket service clients."""


from .ws_client import BaleWebSocketClient


class BaleServiceClient:
    """Base class for small, Telegram-style service-specific clients."""

    SERVICE: str

    def __init__(self, ws: BaleWebSocketClient):
        self.ws = ws

    async def call(
        self,
        method: str,
        payload: bytes = b"",
        *,
        timeout: float | None = None,
    ) -> bytes:
        """Call any RPC in this service using an already serialized payload."""
        kwargs = {"timeout": timeout} if timeout is not None else {}
        return await self.ws.send_request(
            service_name=self.SERVICE,
            method=method,
            payload=payload,
            **kwargs,
        )
