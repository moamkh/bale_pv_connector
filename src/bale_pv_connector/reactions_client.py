"""Message reaction RPCs for :mod:`bale.abacus.v1.Abacus`."""

from .messaging_messages import Peer
from .protobuf_wire import ProtobufMessage
from .service_client import BaleServiceClient


class BaleReactionsClient(BaleServiceClient):
    """Async client for setting, removing, and listing reactions."""

    SERVICE = "bale.abacus.v1.Abacus"

    async def set_reaction(
        self,
        peer_id: int,
        rid: int,
        code: str,
        date: int = 0,
        peer_type: int = Peer.PEER_TYPE_USER,
        source: int = 0,
    ) -> bytes:
        return await self._change_reaction(
            "MessageSetReaction", peer_id, rid, code, date, peer_type, source
        )

    async def remove_reaction(
        self,
        peer_id: int,
        rid: int,
        code: str,
        date: int = 0,
        peer_type: int = Peer.PEER_TYPE_USER,
        source: int = 0,
    ) -> bytes:
        return await self._change_reaction(
            "MessageRemoveReaction", peer_id, rid, code, date, peer_type, source
        )

    async def _change_reaction(
        self,
        method: str,
        peer_id: int,
        rid: int,
        code: str,
        date: int,
        peer_type: int,
        source: int,
    ) -> bytes:
        msg = ProtobufMessage()
        msg.add_message(1, Peer(peer_id, peer_type))
        msg.add_int64(2, rid)
        msg.add_string(3, code)
        msg.add_int64(4, date)
        msg.add_int32(5, source)
        return await self.call(method, msg.serialize())

    async def get_reaction_list(
        self,
        peer_id: int,
        rid: int,
        date: int,
        code: str = "",
        page: int = 0,
        limit: int = 100,
        peer_type: int = Peer.PEER_TYPE_USER,
    ) -> bytes:
        msg = ProtobufMessage()
        msg.add_message(1, Peer(peer_id, peer_type))
        msg.add_int64(2, rid)
        msg.add_int64(3, date)
        msg.add_string(4, code)
        msg.add_int32(5, page)
        msg.add_int32(6, limit)
        return await self.call("GetMessageReactionsList", msg.serialize())
