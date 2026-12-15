# Bale PV client coverage report

**Client:** `bale_pv_connector` 0.4.0
**Reference:** Bale Web 5.11.0, build 189009
**Assessment:** static source/schema comparison plus the package unit suite
**Unit tests:** 88 passed

## Executive result

The client now has **28 endpoint-specific typed RPC paths (4.52%)**. The other **591 endpoints (95.48%)** still require caller-serialized protobuf payloads. All **619 RPCs** can be dispatched through `BaleClient.call_rpc()`, but raw transport access is not equivalent to typed schema or feature coverage.

| Coverage layer | RPCs | Share | Meaning |
|---|---:|---:|---|
| Typed implementation | 28 | 4.52% | Endpoint-specific async method and request serializer |
| Raw-only | 591 | 95.48% | Caller must provide a valid serialized protobuf payload |
| **Raw transport total** | **619** | **100%** | Service/method/payload dispatch through WebSocket |

These percentages measure RPC breadth, not production reliability. No authenticated live conformance suite was run for this iteration.

## Architecture

The implementation retains the package's async, Telegram-like structure:

- `client.py` exposes high-level `BaleClient` methods and the raw `call_rpc()` compatibility layer.
- `service_client.py` provides the shared asynchronous WebSocket service-client base.
- `users_client.py`, `groups_client.py`, `presence_client.py`, `files_client.py`, and `reactions_client.py` isolate endpoint families.
- `messaging_messages.py` and `protobuf_wire.py` contain reusable request/message builders and wire encoding.
- Service methods return raw response bytes until a typed response parser is available.

## Newly implemented families

- **Users:** `GetFullUser`, `AddContact`, `RemoveContact`, `SearchContacts`, `ImportContacts`, `GetContacts`, and `LoadUsers`.
- **Presence:** `SetOnline`, `Typing`, `StopTyping`, `SubscribeToOnline`, and `SubscribeFromOnline`.
- **Files:** `GetNasimFileUrl`, `GetNasimFileUrls`, and `GetNasimFileUploadUrl`, including current optional upload fields.
- **Reactions:** `MessageSetReaction`, `MessageRemoveReaction`, and `GetMessageReactionsList`.
- **AI transcription:** `GetTranscript`, with immediate `mustWait`/`downloadSource` parsing; asynchronous `transcriptReady` updates remain separate.
- **Generic transport:** `BaleClient.call_rpc(service, method, payload)` and inherited `BaleServiceClient.call()` for caller-serialized requests.

## Defects fixed in this iteration

- `StopTyping` now targets `bale.presence.v1.Presence` and uses `peer` plus `typingType`.
- High-level `LoadGroups` now sends repeated group peers rather than an incompatible optimizations payload.
- `MessageRead` now writes `exPeer` to field 3.
- `GetFullGroup` preserves `access_hash` and has a high-level wrapper.
- `UpdateMessage` no longer emits the unsupported extra peer field.
- File download requests now use the extracted repeated-file and ciphertext schema.
- Client metadata and User-Agent now identify build 189009 / Chrome 158.

## Remaining gaps

- **591 RPCs still need endpoint-specific request builders and high-level methods.** Important missing families include chat folders and pins, global search, polls, scheduled messages, stories, magazine, calls, AI, group administration, profile/privacy editing, wallets, banking, gifts, market, mini-apps, and organizations.
- Many implemented methods return raw protobuf bytes; typed response models and parsers remain incomplete.
- File upload negotiation is implemented, but actual chunk upload and download HTTP helpers are not yet implemented.
- Real-time update coverage remains narrower than Bale Web.
- `BaleBaseClient.unary_call()` remains a JSON placeholder and must not be used for protobuf RPCs.
- Authentication session management and most account-management methods remain unimplemented.
- Raw `call_rpc()` deliberately performs no endpoint-specific validation.

## Next implementation order

1. Add typed response parsers for the 28 current RPCs and authenticated integration tests.
2. Complete messaging parity: folders, pins, global search, polls, scheduling, and remaining message operations.
3. Add HTTP file chunk upload/download helpers around the Files RPCs.
4. Implement Stories, Meet, and group administration using the same service-client pattern.
5. Generate request/response models from versioned schemas for the long tail of 46 services.

See [coverage.json](coverage.json) for per-endpoint classifications and [all-endpoints.md](all-endpoints.md) for the complete catalog.
