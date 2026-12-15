import json
from pathlib import Path

import pytest

from .conftest import live_enabled

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
COVERAGE_PATH = PACKAGE_ROOT / "docs" / "bale-web-5.11.0-build-189009" / "coverage.json"
ENDPOINTS = json.loads(COVERAGE_PATH.read_text(encoding="utf-8"))["endpoints"]

LIVE_CASE_COVERED = {
    "bale.auth.v1.Auth/StartPhoneAuth",
    "bale.auth.v1.Auth/ValidateCode",
    "bale.messaging.v2.Messaging/LoadDialogs",
    "bale.messaging.v2.Messaging/LoadHistory",
    "bale.messaging.v2.Messaging/SendMessage",
    "bale.messaging.v2.Messaging/UpdateMessage",
    "bale.messaging.v2.Messaging/DeleteMessage",
    "bale.messaging.v2.Messaging/MessageRead",
    "bale.users.v1.Users/GetContacts",
    "bale.users.v1.Users/SearchContacts",
    "bale.users.v1.Users/GetFullUser",
    "bale.users.v1.Users/LoadUsers",
    "bale.users.v1.Users/ImportContacts",
    "bale.users.v1.Users/AddContact",
    "bale.users.v1.Users/RemoveContact",
    "bale.groups.v1.Groups/LoadGroups",
    "bale.groups.v1.Groups/GetFullGroup",
    "bale.presence.v1.Presence/SetOnline",
    "bale.presence.v1.Presence/Typing",
    "bale.presence.v1.Presence/StopTyping",
    "bale.presence.v1.Presence/SubscribeToOnline",
    "bale.presence.v1.Presence/SubscribeFromOnline",
    "ai.bale.server.Files/GetNasimFileUrl",
    "ai.bale.server.Files/GetNasimFileUrls",
    "ai.bale.server.Files/GetNasimFileUploadUrl",
    "bale.turing.v1.AI/GetTranscript",
    "bale.abacus.v1.Abacus/MessageSetReaction",
    "bale.abacus.v1.Abacus/MessageRemoveReaction",
    "bale.abacus.v1.Abacus/GetMessageReactionsList",
}


@pytest.mark.live
@pytest.mark.parametrize("endpoint", ENDPOINTS, ids=lambda endpoint: endpoint["rpc"])
def test_endpoint_has_a_live_case(endpoint):
    if not live_enabled():
        pytest.skip("Live Bale tests are disabled; set BALE_LIVE=1")
    if endpoint["rpc"] not in LIVE_CASE_COVERED:
        if endpoint["status"] == "missing":
            pytest.skip("No typed request builder; raw empty-payload calls are unsafe and invalid")
        pytest.skip("Typed RPC exists, but this endpoint still needs safe inputs and assertions")
    assert endpoint["status"] == "implemented"
