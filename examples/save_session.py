"""Authenticate once and save a session for the opt-in live test suite."""

import argparse
import asyncio
import getpass
from pathlib import Path

from bale_pv_connector import BaleClient
from bale_pv_connector.dialog_parser import parse_user
from bale_pv_connector.session_store import save_session

DEFAULT_SESSION = Path(__file__).resolve().parent.parent / ".live_sessions" / "default.json"


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phone", help="International phone number, for example 989123456789")
    parser.add_argument("--session", type=Path, default=DEFAULT_SESSION)
    args = parser.parse_args()
    phone = args.phone or input("Phone number: ").strip()
    if not phone.isdigit():
        parser.error("Use digits only, including the country code")

    client = BaleClient()
    try:
        await client.start_phone_auth(phone)
        code = getpass.getpass("Bale verification code: ").strip()
        result = await client.validate_code(code)
        user = parse_user(result.user_raw) if result.user_raw else None
        save_session(args.session, phone, result.jwt, user.get("id") if user else None)
        print(f"Session saved to {args.session}")
        print("The token was not printed. Keep this file private.")
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
