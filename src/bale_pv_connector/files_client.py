"""File URL and upload negotiation RPCs for :mod:`ai.bale.server.Files`."""


from .messaging_messages import File as BaleFile
from .messaging_messages import GetNasimFileUploadUrlRequest
from .protobuf_wire import ProtobufMessage
from .service_client import BaleServiceClient


class BaleFilesClient(BaleServiceClient):
    """Async client for resolving downloads and negotiating uploads."""

    SERVICE = "ai.bale.server.Files"

    async def get_file_url(
        self,
        file_id: int,
        access_hash: int,
        file_storage_version: int = 0,
        ciphertext: bool = False,
    ) -> bytes:
        msg = ProtobufMessage()
        msg.add_message(1, BaleFile(file_id, access_hash, file_storage_version))
        msg.add_bool(2, ciphertext)
        return await self.call("GetNasimFileUrl", msg.serialize())

    async def get_file_urls(
        self,
        files: list[dict[str, int]],
        ciphertext: bool = False,
    ) -> bytes:
        msg = ProtobufMessage()
        for file in files:
            msg.add_message(
                1,
                BaleFile(
                    file["file_id"],
                    file["access_hash"],
                    file.get("file_storage_version", 0),
                ),
            )
        msg.add_bool(2, ciphertext)
        return await self.call("GetNasimFileUrls", msg.serialize())

    async def get_upload_url(
        self,
        expected_size: int,
        name: str,
        mime_type: str,
        uid: int,
        send_type: int,
        peer_type: int = 1,
        access_hash: int = 0,
        crc: int = 0,
        chunk_size: int = 0,
        compressed_size: int = 0,
        file_kind: int = 0,
        temporary_lifetime_days: int = 0,
    ) -> bytes:
        req = GetNasimFileUploadUrlRequest(
            expected_size=expected_size,
            name=name,
            mime_type=mime_type,
            uid=uid,
            send_type=send_type,
            peer_type=peer_type,
            access_hash=access_hash,
            crc=crc,
            chunk_size=chunk_size,
            compressed_size=compressed_size,
            file_kind=file_kind,
            temporary_lifetime_days=temporary_lifetime_days,
        )
        return await self.call("GetNasimFileUploadUrl", req.serialize())
