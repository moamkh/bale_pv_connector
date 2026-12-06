# bale.maviz.v1.MavizStream

Bale Web 5.11.0 build 189009 — 4 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetDifference

- **RPC:** `bale.maviz.v1.MavizStream/GetDifference`
- **Purpose:** Get Difference through bale.maviz.v1.MavizStream. Streams real-time media/call events.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.maviz.v1.MavizStream/GetDifference` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SubscribeToThreadUpdates

- **RPC:** `bale.maviz.v1.MavizStream/SubscribeToThreadUpdates`
- **Purpose:** Subscribe To Thread Updates through bale.maviz.v1.MavizStream. Streams real-time media/call events.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.maviz.v1.MavizStream/SubscribeToThreadUpdates` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `threadId` | `message (vzI)` | thread Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SubscribeToUpdates

- **RPC:** `bale.maviz.v1.MavizStream/SubscribeToUpdates`
- **Purpose:** Subscribe To Updates through bale.maviz.v1.MavizStream. Streams real-time media/call events.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.maviz.v1.MavizStream/SubscribeToUpdates` (not individually verified except where noted)
- **Streaming:** request=false, response=true
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `isMtProto` | `bool` | is Mt Proto. |
| 2 | `ignoreGroupUpdates` | `bool` | ignore Group Updates. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## UnsubscribeFromThreadUpdates

- **RPC:** `bale.maviz.v1.MavizStream/UnsubscribeFromThreadUpdates`
- **Purpose:** Unsubscribe From Thread Updates through bale.maviz.v1.MavizStream. Streams real-time media/call events.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.maviz.v1.MavizStream/UnsubscribeFromThreadUpdates` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `threadId` | `message (vzI)` | thread Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
