import json
import os
from pathlib import Path

import pytest
import pytest_asyncio

from bale_pv_connector import BaleClient
from bale_pv_connector.session_store import load_session

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
SESSION_PATH = Path(os.getenv("BALE_LIVE_SESSION", PACKAGE_ROOT / ".live_sessions" / "default.json"))


def live_enabled() -> bool:
    return os.getenv("BALE_LIVE") == "1"


def writes_enabled() -> bool:
    return os.getenv("BALE_LIVE_ALLOW_WRITES") == "1"


@pytest.fixture(scope="session")
def live_session():
    if not live_enabled():
        pytest.skip("Live Bale tests are disabled; set BALE_LIVE=1")
    if not SESSION_PATH.exists():
        pytest.skip(f"No saved session; run examples/save_session.py first ({SESSION_PATH})")
    return load_session(SESSION_PATH)


@pytest_asyncio.fixture
async def live_client(live_session):
    client = BaleClient(jwt_token=live_session["jwt_token"])
    try:
        await client.connect()
        yield client
    finally:
        await client.close()


@pytest.fixture
def live_file_fixture():
    path = SESSION_PATH.with_name("file_fixture.json")
    if not path.exists():
        pytest.skip("No safe file fixture; run the documented media fixture capture")
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture
def saved_messages_peer(live_session):
    user_id = live_session.get("user_id")
    if not user_id:
        pytest.skip("The saved session has no user_id; authenticate again with save_session.py")
    return user_id
