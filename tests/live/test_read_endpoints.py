import json

import pytest

from bale_pv_connector.exceptions import BaleRpcError
from bale_pv_connector.messaging_messages import DocumentMessage

from .conftest import SESSION_PATH

pytestmark = pytest.mark.live


async def test_session_connects_and_loads_dialogs(live_client):
    result = await live_client.get_dialogs(limit=5)
    assert "dialogs" in result
    assert "user_peers" in result
    assert "group_peers" in result


async def test_history_returns_saved_messages(live_client, saved_messages_peer):
    result = await live_client.get_history(saved_messages_peer, limit=5)
    assert "history" in result
    assert result["history"]


async def test_contacts_load_and_search(live_client):
    contacts = await live_client.get_contacts()
    assert "users" in contacts
    response = await live_client.search_contacts("test")
    assert isinstance(response, bytes)


async def test_user_endpoints(live_client, saved_messages_peer):
    user = await live_client.get_full_user(saved_messages_peer)
    assert isinstance(user, bytes)
    loaded = await live_client.get_users([{"uid": saved_messages_peer}])
    assert "users" in loaded


async def test_group_endpoints_use_discovered_peers(live_client):
    dialogs = await live_client.get_dialogs(limit=10)
    peers = [
        {"group_id": peer["id"], "access_hash": peer.get("access_hash", 0)}
        for peer in dialogs["group_peers"][:2]
    ]
    groups = await live_client.get_groups(peers)
    assert isinstance(groups, list)
    if peers:
        full = await live_client.get_full_group(peers[0]["group_id"], peers[0]["access_hash"])
        assert isinstance(full, bytes)


async def test_presence_subscription_endpoints(live_client, saved_messages_peer):
    assert isinstance(await live_client.set_online(True, timeout=30000), bytes)
    users = [{"uid": saved_messages_peer}]
    assert isinstance(await live_client.subscribe_to_online(users), bytes)
    assert isinstance(await live_client.subscribe_from_online(users), bytes)


async def test_file_endpoints(live_client, live_file_fixture, saved_messages_peer):
    assert isinstance(await live_client.get_file_url(**live_file_fixture), bytes)
    assert isinstance(await live_client.get_file_urls([live_file_fixture]), bytes)
    upload = await live_client.get_upload_url(
        expected_size=38,
        name="bale_pv_live_test.txt",
        mime_type="text/plain",
        uid=saved_messages_peer,
        send_type=0,
    )
    assert isinstance(upload, bytes)
    assert upload


async def test_transcription_validation_endpoint(live_client):
    path = SESSION_PATH.with_name("transcript_fixture.json")
    if not path.exists():
        pytest.skip("No non-sensitive transcription validation fixture")
    fixture = json.loads(path.read_text(encoding="utf-8"))
    voice = DocumentMessage(
        fixture["file_id"],
        fixture["access_hash"],
        fixture["file_size"],
        fixture["name"],
        fixture["mime_type"],
    )
    with pytest.raises(BaleRpcError) as caught:
        await live_client.get_transcript(
            voice, fixture["peer_id"], fixture["rid"], fixture["date"]
        )
    assert caught.value.code == fixture["expected_error_code"]


async def test_transcription_success_with_duration_metadata(live_client):
    path = SESSION_PATH.with_name("transcript_success_fixture.json")
    if not path.exists():
        pytest.skip("No non-sensitive transcription success fixture")
    fixture = json.loads(path.read_text(encoding="utf-8"))
    voice = DocumentMessage(
        fixture["file_id"],
        fixture["access_hash"],
        fixture["file_size"],
        fixture["name"],
        fixture["mime_type"],
        caption="",
        duration=fixture["duration"],
    )
    result = await live_client.get_transcript(
        voice, fixture["peer_id"], fixture["rid"], fixture["date"]
    )
    assert result["must_wait"] is False
    document = result["download_source"]["document_message"]
    assert document["mime_type"] == "text/plain"
    assert document["file_size"] > 0
