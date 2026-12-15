"""
High-level async client for Bale Messenger.

This module wraps the lower-level auth, WebSocket, messaging, groups and user
clients into an ergonomic API similar to popular Telegram clients.

Example::

    import asyncio
    from bale_pv_connector import BaleClient

    async def main():
        client = BaleClient()
        await client.start_phone_auth("989123456789")
        code = input("SMS code: ")
        await client.validate_code(code)
        await client.connect()

        async for update in client.get_updates():
            print(update)

    asyncio.run(main())
"""

import asyncio
import logging
from dataclasses import dataclass
from typing import Any, AsyncIterator, Dict, List, Optional

from .ai_client import BaleAIClient
from .auth_client import BaleAuthClient
from .base_client import DEFAULT_METADATA
from .dialog_parser import (
    parse_get_contacts_response,
    parse_load_dialogs_response,
    parse_load_history_response,
    parse_load_users_response,
)
from .exceptions import BaleAuthError, BaleConnectionError
from .files_client import BaleFilesClient
from .groups_client import BaleGroupsClient
from .messaging_client import BaleMessagingClient
from .messaging_messages import DocumentMessage
from .presence_client import BalePresenceClient
from .reactions_client import BaleReactionsClient
from .update_parser import parse_ws_update
from .users_client import BaleUsersClient

logger = logging.getLogger("bale_pv_connector")


@dataclass
class AuthResult:
    """Result of a successful phone-auth validation."""

    jwt: str
    user_raw: Optional[bytes] = None
    config_raw: Optional[bytes] = None


class BaleClient:
    """Async-first high-level client for Bale Messenger."""

    def __init__(
        self,
        jwt_token: Optional[str] = None,
        session_id: Optional[str] = None,
        metadata: Optional[Dict[str, str]] = None,
    ):
        self.metadata = {**DEFAULT_METADATA, **(metadata or {})}
        if session_id:
            self.metadata["session_id"] = session_id
            self.metadata["mt_session_id"] = session_id

        self._jwt_token: Optional[str] = jwt_token
        self._last_transaction_hash: str = ""
        self._auth_client = BaleAuthClient(metadata=self.metadata)
        self._messaging_client: Optional[BaleMessagingClient] = None
        self._ai_client: Optional[BaleAIClient] = None
        self._groups_client: Optional[BaleGroupsClient] = None
        self._users_client: Optional[BaleUsersClient] = None
        self._presence_client: Optional[BalePresenceClient] = None
        self._files_client: Optional[BaleFilesClient] = None
        self._reactions_client: Optional[BaleReactionsClient] = None
        self._update_queue: asyncio.Queue[bytes] = asyncio.Queue()

        if jwt_token:
            self._set_jwt(jwt_token)

    # ------------------------------------------------------------------
    # Auth
    # ------------------------------------------------------------------
    async def start_phone_auth(
        self,
        phone_number: str,
        device_title: str = "bale_pv_connector",
        send_code_type: int = 1,
        options: Optional[List[int]] = None,
    ) -> Dict[str, Any]:
        """Request an SMS code for ``phone_number``.

        Returns a dict containing ``transaction_hash`` and other fields.
        """
        result = await self._auth_client.start_phone_auth(
            phone_number=phone_number,
            device_title=device_title,
            send_code_type=send_code_type,
            options=options,
        )
        self._last_transaction_hash = result.get("transaction_hash", "")
        return result

    async def validate_code(
        self,
        code: str,
        transaction_hash: Optional[str] = None,
    ) -> AuthResult:
        """Validate the SMS code and obtain a JWT.

        If ``transaction_hash`` is omitted, the last value returned by
        :meth:`start_phone_auth` is used.
        """
        if transaction_hash is None:
            transaction_hash = getattr(self, "_last_transaction_hash", "")
        if not transaction_hash:
            raise BaleAuthError("transaction_hash is required")

        result = await self._auth_client.validate_code(
            transaction_hash=transaction_hash,
            code=code,
        )
        jwt = result.get("jwt")
        if not jwt:
            raise BaleAuthError("ValidateCode did not return a JWT")
        self._set_jwt(jwt)
        return AuthResult(
            jwt=jwt,
            user_raw=result.get("user_raw"),
            config_raw=result.get("config_raw"),
        )

    def _set_jwt(self, jwt_token: str) -> None:
        self._jwt_token = jwt_token
        self._auth_client.set_jwt_token(jwt_token)
        self._messaging_client = BaleMessagingClient(
            jwt_token=jwt_token,
            metadata=self.metadata,
            update_queue=self._update_queue,
        )
        ws = self._messaging_client.ws
        self._ai_client = BaleAIClient(ws)
        self._groups_client = BaleGroupsClient(ws)
        self._users_client = BaleUsersClient(ws)
        self._presence_client = BalePresenceClient(ws)
        self._files_client = BaleFilesClient(ws)
        self._reactions_client = BaleReactionsClient(ws)

    @property
    def jwt_token(self) -> Optional[str]:
        return self._jwt_token

    # ------------------------------------------------------------------
    # Connection
    # ------------------------------------------------------------------
    async def connect(self) -> None:
        """Open the WebSocket connection (requires a valid JWT)."""
        if not self._messaging_client:
            raise BaleConnectionError(
                "No JWT token. Authenticate with start_phone_auth -> validate_code first."
            )
        await self._messaging_client.connect()
        logger.info("BaleClient connected")

    async def close(self) -> None:
        """Close the WebSocket connection."""
        if self._messaging_client:
            await self._messaging_client.close()
        await self._auth_client.close()

    async def __aenter__(self) -> "BaleClient":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        await self.close()

    @property
    def is_connected(self) -> bool:
        if not self._messaging_client:
            return False
        return self._messaging_client.ws.is_connected

    async def call_rpc(self, service: str, method: str, payload: bytes = b"") -> bytes:
        """Call an endpoint with a caller-serialized protobuf payload.

        This is the raw compatibility layer for methods that do not yet have a
        typed request builder. It does not validate endpoint-specific fields.
        """
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        return await self._messaging_client.ws.send_request(service, method, payload)

    # ------------------------------------------------------------------
    # Conversations
    # ------------------------------------------------------------------
    async def get_dialogs(
        self,
        limit: int = 100,
        exclude_pinned: bool = False,
        dialog_type: int = 0,
    ) -> Dict[str, Any]:
        """Fetch the conversation list.

        Returns a dict with ``dialogs``, ``users``, ``groups``,
        ``user_peers`` and ``group_peers``.
        """
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        raw = await self._messaging_client.load_dialogs(
            limit=limit,
            exclude_pinned=exclude_pinned,
            dialog_type=dialog_type,
        )
        return parse_load_dialogs_response(raw)

    async def get_groups(
        self,
        group_peers: Optional[List[Dict[str, int]]] = None,
    ) -> List[Dict[str, Any]]:
        """Load details for the supplied group/channel peers."""
        if not self._groups_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        return await self._groups_client.load_groups(group_peers=group_peers)

    async def get_history(
        self,
        peer_id: int,
        peer_type: int = 1,
        limit: int = 50,
    ) -> Dict[str, Any]:
        """Fetch message history for a peer."""
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        raw = await self._messaging_client.load_history(
            peer_id=peer_id,
            peer_type=peer_type,
            limit=limit,
        )
        return parse_load_history_response(raw, peer={"type": peer_type, "id": peer_id})

    async def get_users(
        self,
        user_peers: List[Dict[str, int]],
    ) -> Dict[str, Any]:
        """Resolve user details for the given peer list.

        Each peer should be a dict with ``uid`` and optionally
        ``access_hash``.
        """
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        raw = await self._messaging_client.load_users(user_peers)
        return parse_load_users_response(raw)

    async def get_contacts(
        self,
        contacts_hash: str = "",
    ) -> Dict[str, Any]:
        """Fetch the authenticated account's contact list."""
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        raw = await self._messaging_client.get_contacts(contacts_hash=contacts_hash)
        return parse_get_contacts_response(raw)

    def _require_service(self, name: str):
        client = getattr(self, f"_{name}_client", None)
        if client is None:
            raise BaleConnectionError("Client is not connected/authenticated")
        return client

    async def get_full_user(self, user_id: int, access_hash: int = 0) -> bytes:
        return await self._require_service("users").get_full_user(user_id, access_hash)

    async def get_full_group(self, group_id: int, access_hash: int = 0) -> bytes:
        return await self._require_service("groups").get_full_group(group_id, access_hash)

    async def import_contacts(
        self,
        phones: List[Dict[str, Any]],
        optimizations: Optional[List[int]] = None,
    ) -> bytes:
        return await self._require_service("users").import_contacts(phones, optimizations)

    async def add_contact(self, uid: int, access_hash: int = 0) -> bytes:
        return await self._require_service("users").add_contact(uid, access_hash)

    async def remove_contact(self, uid: int, access_hash: int = 0) -> bytes:
        return await self._require_service("users").remove_contact(uid, access_hash)

    async def search_contacts(
        self,
        query: str,
        optimizations: Optional[List[int]] = None,
    ) -> bytes:
        return await self._require_service("users").search_contacts(query, optimizations)

    async def set_online(
        self,
        is_online: bool = True,
        timeout: int = 0,
        device_type: int = 0,
        device_category: str = "",
    ) -> bytes:
        return await self._require_service("presence").set_online(
            is_online, timeout, device_type, device_category
        )

    async def typing(self, peer_id: int, peer_type: int = 1, typing_type: int = 0) -> bytes:
        return await self._require_service("presence").typing(peer_id, peer_type, typing_type)

    async def subscribe_to_online(self, users: List[Dict[str, int]]) -> bytes:
        return await self._require_service("presence").subscribe_to_online(users)

    async def subscribe_from_online(self, users: List[Dict[str, int]]) -> bytes:
        return await self._require_service("presence").subscribe_from_online(users)

    async def get_file_url(
        self,
        file_id: int,
        access_hash: int,
        file_storage_version: int = 0,
        ciphertext: bool = False,
    ) -> bytes:
        return await self._require_service("files").get_file_url(
            file_id, access_hash, file_storage_version, ciphertext
        )

    async def get_file_urls(self, files: List[Dict[str, int]], ciphertext: bool = False) -> bytes:
        return await self._require_service("files").get_file_urls(files, ciphertext)

    async def get_upload_url(self, **kwargs: Any) -> bytes:
        return await self._require_service("files").get_upload_url(**kwargs)

    async def get_transcript(
        self,
        voice: DocumentMessage,
        peer_id: int,
        rid: int,
        date: int,
        peer_type: int = 1,
        access_hash: int = 0,
        seq: int = 0,
    ) -> Dict[str, Any]:
        return await self._require_service("ai").get_transcript(
            voice, peer_id, rid, date, peer_type, access_hash, seq
        )

    async def set_reaction(self, peer_id: int, rid: int, code: str, **kwargs: Any) -> bytes:
        return await self._require_service("reactions").set_reaction(peer_id, rid, code, **kwargs)

    async def remove_reaction(self, peer_id: int, rid: int, code: str, **kwargs: Any) -> bytes:
        return await self._require_service("reactions").remove_reaction(
            peer_id, rid, code, **kwargs
        )

    async def get_reaction_list(self, peer_id: int, rid: int, date: int, **kwargs: Any) -> bytes:
        return await self._require_service("reactions").get_reaction_list(
            peer_id, rid, date, **kwargs
        )

    # ------------------------------------------------------------------
    # Messaging
    # ------------------------------------------------------------------
    async def send_message(
        self,
        peer_id: int,
        text: str,
        reply_to_message_id: Optional[int] = None,
        access_hash: Optional[int] = None,
    ) -> None:
        """Send a text message to a peer."""
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        await self._messaging_client.send_message(
            peer_id=peer_id,
            text=text,
            reply_to_message_id=reply_to_message_id,
            access_hash=access_hash,
        )

    async def edit_message(
        self,
        peer_id: int,
        message_id: int,
        text: str,
    ) -> bytes:
        """Edit an existing message."""
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        return await self._messaging_client.update_message(
            peer_id=peer_id,
            message_id=message_id,
            text=text,
        )

    async def delete_messages(
        self,
        peer_id: int,
        message_ids: List[int],
    ) -> bytes:
        """Delete one or more messages."""
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        return await self._messaging_client.delete_message(peer_id, message_ids)

    async def mark_read(
        self,
        peer_id: int,
        max_id: int,
    ) -> bytes:
        """Mark messages as read up to ``max_id``."""
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        return await self._messaging_client.message_read(peer_id, max_id)

    async def stop_typing(self, peer_id: int, peer_type: int = 1, typing_type: int = 0) -> bytes:
        """Clear a peer typing indicator through the presence service."""
        return await self._require_service("presence").stop_typing(
            peer_id, peer_type, typing_type
        )

    # ------------------------------------------------------------------
    # Updates
    # ------------------------------------------------------------------
    async def get_updates(self) -> AsyncIterator[Dict[str, Any]]:
        """Async iterator over incoming server updates.

        Updates are parsed into readable dicts. Unknown or unparseable
        frames are skipped.
        """
        if not self._messaging_client:
            raise BaleConnectionError("Client is not connected/authenticated")
        while True:
            raw = await self._update_queue.get()
            parsed = parse_ws_update(raw)
            if parsed is not None:
                yield parsed
