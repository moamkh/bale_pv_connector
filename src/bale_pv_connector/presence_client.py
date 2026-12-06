"""Presence and typing RPCs for :mod:`bale.presence.v1.Presence`."""


from .messaging_messages import Peer, StopTypingRequest, UserOutPeer
from .protobuf_wire import ProtobufMessage
from .service_client import BaleServiceClient


class BalePresenceClient(BaleServiceClient):
    """Async client for online state, typing, and presence subscriptions."""

    SERVICE = "bale.presence.v1.Presence"

    async def set_online(
        self,
        is_online: bool = True,
        timeout: int = 0,
        device_type: int = 0,
        device_category: str = "",
    ) -> bytes:
        msg = ProtobufMessage()
        msg.add_bool(1, is_online)
        msg.add_int64(2, timeout)
        msg.add_int32(3, device_type)
        if device_category:
            msg.add_message(4, ProtobufMessage().add_string(1, device_category))
        return await self.call("SetOnline", msg.serialize())

    async def typing(self, peer_id: int, peer_type: int = Peer.PEER_TYPE_USER, typing_type: int = 0) -> bytes:
        msg = ProtobufMessage()
        msg.add_message(1, Peer(peer_id, peer_type))
        msg.add_int32(3, typing_type)
        return await self.call("Typing", msg.serialize())

    async def stop_typing(
        self,
        peer_id: int,
        peer_type: int = Peer.PEER_TYPE_USER,
        typing_type: int = 0,
    ) -> bytes:
        req = StopTypingRequest(peer_id, peer_type, typing_type)
        return await self.call("StopTyping", req.serialize())

    async def subscribe_to_online(self, users: list[dict[str, int]]) -> bytes:
        return await self._subscribe("SubscribeToOnline", users)

    async def subscribe_from_online(self, users: list[dict[str, int]]) -> bytes:
        return await self._subscribe("SubscribeFromOnline", users)

    async def _subscribe(self, method: str, users: list[dict[str, int]]) -> bytes:
        msg = ProtobufMessage()
        for user in users:
            msg.add_message(1, UserOutPeer(user["uid"], user.get("access_hash", 0)))
        return await self.call(method, msg.serialize())
