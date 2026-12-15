# bale.turing.v1.AI

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.4.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetTranscript

- **RPC:** `bale.turing.v1.AI/GetTranscript`
- **Purpose:** Get Transcript through bale.turing.v1.AI. Provides Bale AI conversations and AI operations.
- **Client status:** **implemented**
- **Client assessment:** Typed DocumentMessage/ExPeer/MessageId request and immediate mustWait/downloadSource response parser implemented. Async transcriptReady updates remain separate.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.turing.v1.AI/GetTranscript` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `voice` | `message (dHq)` | voice. |
| 2 | `outPeer` | `message (AQ)` | out Peer. |
| 3 | `messageId` | `message (vzI)` | message Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SendEvent

- **RPC:** `bale.turing.v1.AI/SendEvent`
- **Purpose:** Send Event through bale.turing.v1.AI. Provides Bale AI conversations and AI operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.turing.v1.AI/SendEvent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
