import pytest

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
