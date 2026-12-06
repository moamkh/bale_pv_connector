# Authenticated live testing

Live tests are optional and disabled during normal development. They use a real Bale personal account and a saved JWT session. Never commit the session file or print its token.

## 1. Authenticate once

From `packages/bale-pv-client`:

```bash
python examples/save_session.py --phone 989123456789
```

Enter the verification code at the hidden prompt. The session is saved to:

```text
.live_sessions/default.json
```

Use `--session PATH` to select another file, or set `BALE_LIVE_SESSION` when running tests. If Bale expires the session, rerun the same command; normal test runs never request an SMS code.

## 2. Run read-only live tests

Bash:

```bash
BALE_LIVE=1 python -m pytest tests/live
```

PowerShell:

```powershell
$env:BALE_LIVE = "1"
python -m pytest tests/live
Remove-Item Env:BALE_LIVE
```

The default suite connects with the saved session and tests dialogs, contacts, users, discovered groups, and presence subscriptions. Media tests require a non-sensitive file fixture.

## 3. Enable message writes

Message tests send a uniquely marked message to **Saved Messages**, exercise reactions/edit/read/typing, and delete that message in `finally`.

```bash
BALE_LIVE=1 BALE_LIVE_ALLOW_WRITES=1 python -m pytest tests/live/test_write_endpoints.py
```

Contact mutation tests additionally require:

```bash
BALE_LIVE_TEST_CONTACT=989123456789
BALE_LIVE_TEST_CONTACT_NAME="Bale PV Test Contact"
```

`AddContact` and `RemoveContact` use a known peer rather than a phone number. To exercise them, also set `BALE_LIVE_TEST_CONTACT_UID` and, when required, `BALE_LIVE_TEST_CONTACT_ACCESS_HASH`.

## Endpoint catalog and safety

`test_endpoint_catalog.py` enumerates all 619 endpoints from the versioned coverage document. An endpoint without a typed request builder, safe inputs, or assertions is reported as skipped. The suite deliberately does **not** send empty protobuf payloads: that would produce misleading results and could trigger destructive operations.

Authentication is covered by `save_session.py`; it is not repeated on every test run because that would request unnecessary codes and could replace the saved session.

The following require separate explicit review and are not automatically called:

- Payments, transfers, wallets, banking, gifts, purchases, and subscriptions
- Account deletion, phone changes, password changes, and session termination
- Group/channel administration, invitations, bans, and ownership changes
- Bulk messaging, advertising, public posts, stories, calls, and messages to other users
- Raw-only endpoints without a validated request schema

Normal unit tests remain available with `python -m pytest` and require no credentials.
