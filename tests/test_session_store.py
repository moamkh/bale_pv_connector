import json

import pytest

from bale_pv_connector.session_store import load_session, save_session


def test_session_round_trip(tmp_path):
    path = tmp_path / "nested" / "session.json"
    save_session(path, "989123456789", "secret-token", 123)
    assert load_session(path) == {
        "version": 1,
        "phone_number": "989123456789",
        "jwt_token": "secret-token",
        "user_id": 123,
    }
    assert not list(path.parent.glob("*.tmp"))


def test_load_session_rejects_incomplete_file(tmp_path):
    path = tmp_path / "session.json"
    path.write_text(json.dumps({"version": 1}), encoding="utf-8")
    with pytest.raises(ValueError, match="Incomplete"):
        load_session(path)


def test_load_session_rejects_unknown_version(tmp_path):
    path = tmp_path / "session.json"
    path.write_text(json.dumps({"version": 2}), encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported"):
        load_session(path)
