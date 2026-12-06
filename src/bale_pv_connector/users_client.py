"""User profile and contact RPCs for :mod:`bale.users.v1.Users`."""

from typing import Any

from .messaging_messages import (
    GetContactsRequest,
    ImportContactsRequest,
    PhoneContact,
    SearchContactsRequest,
    UserOutPeer,
)
from .protobuf_wire import ProtobufMessage
from .service_client import BaleServiceClient


class UserContactRequest:
    """AddContact/RemoveContact request with a known user id and access hash."""

    def __init__(self, uid: int, access_hash: int = 0):
        self.uid = uid
        self.access_hash = access_hash

    def serialize(self) -> bytes:
        msg = ProtobufMessage()
        msg.add_int32(1, self.uid)
        msg.add_int64(2, self.access_hash)
        return msg.serialize()


class BaleUsersClient(BaleServiceClient):
    """Async client for profiles, contacts, privacy, and user lookups."""

    SERVICE = "bale.users.v1.Users"

    async def get_full_user(self, user_id: int, access_hash: int = 0) -> bytes:
        msg = ProtobufMessage()
        msg.add_message(1, UserOutPeer(user_id, access_hash))
        return await self.call("GetFullUser", msg.serialize())

    async def get_contacts(
        self,
        contacts_hash: str = "",
        optimizations: list[int] | None = None,
    ) -> bytes:
        req = GetContactsRequest(contacts_hash, optimizations)
        return await self.call("GetContacts", req.serialize())

    async def search_contacts(
        self,
        query: str,
        optimizations: list[int] | None = None,
    ) -> bytes:
        req = SearchContactsRequest(query, optimizations)
        return await self.call("SearchContacts", req.serialize())

    async def add_contact(self, uid: int, access_hash: int = 0) -> bytes:
        return await self.call("AddContact", UserContactRequest(uid, access_hash).serialize())

    async def remove_contact(self, uid: int, access_hash: int = 0) -> bytes:
        return await self.call("RemoveContact", UserContactRequest(uid, access_hash).serialize())

    async def import_contacts(
        self,
        phones: list[dict[str, Any]],
        optimizations: list[int] | None = None,
    ) -> bytes:
        contacts = []
        for entry in phones:
            phone_number = entry["phone_number"]
            if isinstance(phone_number, str):
                phone_number = int(phone_number.replace("+", "").replace(" ", ""))
            contacts.append(PhoneContact(phone_number, entry.get("name")))
        req = ImportContactsRequest(contacts, optimizations)
        return await self.call("ImportContacts", req.serialize())
