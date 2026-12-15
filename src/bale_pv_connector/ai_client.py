"""AI transcription RPCs for :mod:`bale.turing.v1.AI`."""

from typing import Any

from .dialog_parser import parse_document_message
from .messaging_messages import DocumentMessage, ExPeer, Peer
from .protobuf_wire import ProtobufMessage, ProtobufParser
from .service_client import BaleServiceClient


class MessageId:
    """Bale message identity used by transcription and thread operations."""

    def __init__(self, rid: int, date: int, seq: int = 0):
        self.rid = rid
        self.date = date
        self.seq = seq

    def serialize(self) -> bytes:
        msg = ProtobufMessage()
        msg.add_int64(1, self.date)
        msg.add_int64(2, self.rid)
        msg.add_int64(3, self.seq)
        return msg.serialize()


def document_from_parsed(content: dict[str, Any]) -> DocumentMessage:
    """Rebuild a complete document from ``get_history``/update parsing."""
    return DocumentMessage(
        file_id=content["file_id"],
        access_hash=content["access_hash"],
        file_size=content["file_size"],
        name=content["name"],
        mime_type=content["mime_type"],
        caption=content.get("caption") or "",
        ext=content.get("ext_raw"),
        duration=content.get("duration"),
    )


def parse_transcript_response(data: bytes) -> dict[str, Any]:
    """Parse the immediate response; a transcript may instead arrive by update."""
    fields = ProtobufParser(data).parse()
    result: dict[str, Any] = {
        "must_wait": bool(fields.get(1, [0])[0]),
        "download_source": None,
    }
    source = fields.get(2, [None])[0]
    if isinstance(source, bytes):
        source_fields = ProtobufParser(source).parse()
        document = source_fields.get(1, [None])[0]
        if isinstance(document, bytes):
            result["download_source"] = {
                "document_message": parse_document_message(document)
            }
    return result


class BaleAIClient(BaleServiceClient):
    """Async client for voice transcription."""

    SERVICE = "bale.turing.v1.AI"

    async def get_transcript(
        self,
        voice: DocumentMessage,
        peer_id: int,
        rid: int,
        date: int,
        peer_type: int = Peer.PEER_TYPE_USER,
        access_hash: int = 0,
        seq: int = 0,
    ) -> dict[str, Any]:
        """Request transcription of an existing voice document.

        When ``must_wait`` is true, the transcript arrives separately in a
        ``transcriptReady`` update rather than in this immediate response.
        """
        msg = ProtobufMessage()
        msg.add_message(1, voice)
        msg.add_message(2, ExPeer(peer_id, peer_type, access_hash))
        msg.add_message(3, MessageId(rid, date, seq))
        raw = await self.call("GetTranscript", msg.serialize())
        return parse_transcript_response(raw)
