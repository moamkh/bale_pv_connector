# Live evidence for priority schemas

Target: Bale Web 5.11.0 build 189009. Captured with Playwright and an authenticated Saved Messages test session. Probe messages/files were deleted afterward. Authentication tokens, signed upload URLs, and personal data are intentionally omitted.

## Add Contact

UI: Contacts → Add contact → Phone number.

Confirmed RPC: `bale.users.v1.Users/ImportContacts` (not `AddContact`).

```text
phones[0].phoneNumber: int64 international number
phones[0].name: StringValue display name
optimizations: [] (field 3, packed int32 when non-empty)
```

`AddContact` is a separate RPC using `uid` and `accessHash` for an already-known user.

## Text SendMessage

Confirmed RPC: `bale.messaging.v2.Messaging/SendMessage`.

```text
1 peer: Peer { 1 type, 2 id }
2 rid: client-generated int64
3 message: Message { 15 textMessage { 1 text, 2 empty formatting/mentions } }
6 exPeer: same peer for Saved Messages
```

The server acknowledgement contained the server date and request metadata, not the assigned RID. Clients must retain the RID they generate.

## Media upload

Confirmed negotiation RPC: `ai.bale.server.Files/GetNasimFileUploadUrl`.

Observed fields:

```text
1 expectedSize: 38
2 crc: 0
3 uid: Saved Messages user id
4 name: media_probe.txt
5 mimeType: text/plain
6 exPeer: ExPeer { 1 type=1, 2 id=user id, 3 accessHash=0 }
7 sendType: wrapper/enum value 0
```

The returned opaque upload location was then used for an HTTP `PUT` to `/shard_upload/...` with `Content-Type: multipart/form-data`. Signed URLs are not included.

Confirmed document `SendMessage` structure:

```text
1 peer: Peer
2 rid: client-generated int64
3 message.document (field 4): DocumentMessage
6 exPeer: Peer

DocumentMessage:
1 fileId: server-assigned int64 file id
2 accessHash: server-issued int64
3 fileSize: 38
4 name: media_probe.txt
5 mimeType: text/plain
8 caption: empty text/formatting structure in this probe
```

## Existing-file downloads

The same probe file reference was used as a safe fixture for `GetNasimFileUrl` and `GetNasimFileUrls`. No persistent file ID or access hash is stored in this document; live tests discover or receive fixtures through their local session instead.

## Schema files

- `priority-schemas.json`: 164 RPC definitions and 252 recursively resolved nested message definitions.
- `priority-schemas.md`: readable request-field tables for Messaging, Files, Groups/channels, Users/contacts, Presence, and Reactions.

The schemas come from current client encoder/decoder functions. Minified aliases are retained so they can be traced back to the source bundle. They are not official `.proto` files and should be verified with live fixtures before implementing each method.
