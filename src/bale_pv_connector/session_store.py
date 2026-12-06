"""Local persistence for explicitly user-supplied Bale live-test sessions."""

import json
import os
from contextlib import suppress
from pathlib import Path
from typing import Any

SESSION_VERSION = 1


def save_session(path: str | Path, phone_number: str, jwt_token: str, user_id: int | None = None) -> None:
    """Save a reusable session without logging its token."""
    session_path = Path(path)
    session_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = session_path.with_suffix(session_path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(
            {
                "version": SESSION_VERSION,
                "phone_number": phone_number,
                "jwt_token": jwt_token,
                "user_id": user_id,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    with suppress(OSError):
        os.chmod(temporary, 0o600)
    temporary.replace(session_path)


def load_session(path: str | Path) -> dict[str, Any]:
    """Load and validate a session created by :func:`save_session`."""
    session_path = Path(path)
    data = json.loads(session_path.read_text(encoding="utf-8"))
    if data.get("version") != SESSION_VERSION:
        raise ValueError(f"Unsupported Bale session version in {session_path}")
    if not data.get("phone_number") or not data.get("jwt_token"):
        raise ValueError(f"Incomplete Bale session in {session_path}")
    return data
