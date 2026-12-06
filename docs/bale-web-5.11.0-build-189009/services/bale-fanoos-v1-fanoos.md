# bale.fanoos.v1.fanoos

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## Send

- **RPC:** `bale.fanoos.v1.fanoos/Send`
- **Purpose:** Send through bale.fanoos.v1.fanoos. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.fanoos.v1.fanoos/Send` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `eventName` | `string` | event Name. |
| 2 | `items` | `message (I8)` | items. |
| 3 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SendBatch

- **RPC:** `bale.fanoos.v1.fanoos/SendBatch`
- **Purpose:** Send Batch through bale.fanoos.v1.fanoos. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.fanoos.v1.fanoos/SendBatch` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
