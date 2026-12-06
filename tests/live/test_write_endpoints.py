import os
import random
import time
import uuid

import pytest

from bale_pv_connector.dialog_parser import parse_send_message_response

from .conftest import writes_enabled

pytestmark = [pytest.mark.live, pytest.mark.live_write]


async def test_saved_messages_messaging_and_reactions(live_client, saved_messages_peer):
    if not writes_enabled():
        pytest.skip("Write tests are disabled; set BALE_LIVE_ALLOW_WRITES=1")

    marker = uuid.uuid4().hex
    original = f"bale-pv live test {marker}"
    edited = f"{original} edited"
    rid = random.randint(2**60, 2**63 - 1)
    raw = await live_client._messaging_client.send_message(
        saved_messages_peer, original, random_id=rid
    )
    ack = parse_send_message_response(raw)
    date = ack["date"]
    assert date is not None

    try:
        await live_client.set_reaction(saved_messages_peer, rid, "👍", date=date or 0)
        reactions = await live_client.get_reaction_list(
            saved_messages_peer, rid, date or 0, code="👍"
        )
        assert isinstance(reactions, bytes)
        await live_client.remove_reaction(saved_messages_peer, rid, "👍", date=date or 0)
        await live_client.edit_message(saved_messages_peer, rid, edited)
        await live_client.mark_read(saved_messages_peer, date or int(time.time()))
        await live_client.typing(saved_messages_peer)
        await live_client.stop_typing(saved_messages_peer)
    finally:
        await live_client.delete_messages(saved_messages_peer, [rid])


async def test_contact_writes_require_test_contact(live_client):
    if not writes_enabled():
        pytest.skip("Contact writes are disabled; set BALE_LIVE_ALLOW_WRITES=1")
    phone = os.getenv("BALE_LIVE_TEST_CONTACT")
    name = os.getenv("BALE_LIVE_TEST_CONTACT_NAME", "Bale PV Test Contact")
    if not phone:
        pytest.skip("Set BALE_LIVE_TEST_CONTACT and BALE_LIVE_TEST_CONTACT_NAME")
    result = await live_client.import_contacts([{"phone_number": phone, "name": name}])
    assert isinstance(result, bytes)
    uid = os.getenv("BALE_LIVE_TEST_CONTACT_UID")
    if uid:
        access_hash = int(os.getenv("BALE_LIVE_TEST_CONTACT_ACCESS_HASH", "0"))
        assert isinstance(await live_client.add_contact(int(uid), access_hash), bytes)
        assert isinstance(await live_client.remove_contact(int(uid), access_hash), bytes)
