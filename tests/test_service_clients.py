from unittest.mock import AsyncMock

import pytest

from bale_pv_connector.client import BaleClient
from bale_pv_connector.files_client import BaleFilesClient
from bale_pv_connector.groups_client import GetFullGroupRequest
from bale_pv_connector.messaging_messages import (
    LoadHistoryRequest,
    MessageReadRequest,
    StopTypingRequest,
)
from bale_pv_connector.presence_client import BalePresenceClient
from bale_pv_connector.protobuf_wire import ProtobufParser
from bale_pv_connector.reactions_client import BaleReactionsClient
from bale_pv_connector.users_client import BaleUsersClient


def test_load_history_defaults_match_bale_web_latest_page():
    fields = ProtobufParser(LoadHistoryRequest(123).serialize()).parse()
    assert fields[2] == [(1 << 64) - 1]
    assert fields[4] == [2]
    assert fields[5] == [50]


def test_message_read_uses_ex_peer_field_three():
    fields = ProtobufParser(MessageReadRequest(123, 456).serialize()).parse()
    assert fields[2] == [456]
    assert 3 in fields
    assert 6 not in fields


def test_stop_typing_uses_presence_schema():
    fields = ProtobufParser(StopTypingRequest(123, typing_type=1).serialize()).parse()
    assert fields[2] == [1]
    assert 6 not in fields


def test_get_full_group_preserves_access_hash():
    fields = ProtobufParser(GetFullGroupRequest(123, 456).serialize()).parse()
    peer = ProtobufParser(fields[1][0]).parse()
    assert peer[1] == [123]
    assert peer[2] == [456]


@pytest.mark.asyncio
async def test_users_client_contact_methods_use_correct_service_and_payload():
    ws = AsyncMock()
    client = BaleUsersClient(ws)
    await client.add_contact(123, 456)
    method = ws.send_request.await_args.kwargs
    assert method["service_name"] == "bale.users.v1.Users"
    assert method["method"] == "AddContact"
    fields = ProtobufParser(method["payload"]).parse()
    assert fields[1] == [123]
    assert fields[2] == [456]


@pytest.mark.asyncio
async def test_presence_client_uses_presence_service_and_typing_field():
    ws = AsyncMock()
    client = BalePresenceClient(ws)
    await client.typing(123, typing_type=2)
    method = ws.send_request.await_args.kwargs
    assert method["service_name"] == "bale.presence.v1.Presence"
    assert method["method"] == "Typing"
    assert ProtobufParser(method["payload"]).parse()[3] == [2]


@pytest.mark.asyncio
async def test_files_client_serializes_repeated_files_and_ciphertext():
    ws = AsyncMock()
    client = BaleFilesClient(ws)
    await client.get_file_urls([{"file_id": 10, "access_hash": 20}], ciphertext=True)
    method = ws.send_request.await_args.kwargs
    assert method["method"] == "GetNasimFileUrls"
    fields = ProtobufParser(method["payload"]).parse()
    assert len(fields[1]) == 1
    assert fields[2] == [1]


@pytest.mark.asyncio
async def test_upload_url_includes_current_optional_fields():
    ws = AsyncMock()
    client = BaleFilesClient(ws)
    await client.get_upload_url(
        expected_size=100,
        name="a.txt",
        mime_type="text/plain",
        uid=123,
        send_type=6,
        compressed_size=90,
        file_kind=1,
        temporary_lifetime_days=7,
    )
    fields = ProtobufParser(ws.send_request.await_args.kwargs["payload"]).parse()
    assert fields[9] == [90]
    assert fields[10] == [1]
    assert fields[11] == [7]


@pytest.mark.asyncio
async def test_reaction_builder_contains_message_identity_and_code():
    ws = AsyncMock()
    client = BaleReactionsClient(ws)
    await client.set_reaction(123, 456, "👍", date=789)
    method = ws.send_request.await_args.kwargs
    assert method["service_name"] == "bale.abacus.v1.Abacus"
    assert method["method"] == "MessageSetReaction"
    fields = ProtobufParser(method["payload"]).parse()
    assert fields[2] == [456]
    assert fields[3] == ["👍".encode()]
    assert fields[4] == [789]


@pytest.mark.asyncio
async def test_raw_rpc_escape_hatch_preserves_service_method_and_payload():
    client = BaleClient(jwt_token="token")
    client._messaging_client.ws.send_request = AsyncMock(return_value=b"response")
    result = await client.call_rpc("bale.test.v1.Test", "Method", b"payload")
    assert result == b"response"
    client._messaging_client.ws.send_request.assert_awaited_once_with(
        "bale.test.v1.Test", "Method", b"payload"
    )
