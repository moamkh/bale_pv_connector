# bale.message_stream.v1.MessageStream

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## CancelMessageStream

- **RPC:** `bale.message_stream.v1.MessageStream/CancelMessageStream`
- **Purpose:** Cancel Message Stream through bale.message_stream.v1.MessageStream. Streams message-related events.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.message_stream.v1.MessageStream/CancelMessageStream` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `messageId` | `message (vzI)` | message Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ReceiveMessageStream

- **RPC:** `bale.message_stream.v1.MessageStream/ReceiveMessageStream`
- **Purpose:** Receive Message Stream through bale.message_stream.v1.MessageStream. Streams message-related events.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.message_stream.v1.MessageStream/ReceiveMessageStream` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `messageId` | `message (vzI)` | message Id. |
| 3 | `fromChunkId` | `optional wrapper (as)` | from Chunk Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
