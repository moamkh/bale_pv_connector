# ai.bale.pushak.Push

Bale Web 5.11.0 build 189009 — 5 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## RegisterGooglePush

- **RPC:** `ai.bale.pushak.Push/RegisterGooglePush`
- **Purpose:** Register Google Push through ai.bale.pushak.Push. Registers and manages push-notification delivery.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.pushak.Push/RegisterGooglePush` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `projectId` | `int64` | project Id. |
| 2 | `token` | `string` | token. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## RegisterPush

- **RPC:** `ai.bale.pushak.Push/RegisterPush`
- **Purpose:** Register Push through ai.bale.pushak.Push. Registers and manages push-notification delivery.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.pushak.Push/RegisterPush` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `pushVersion` | `int32` | push Version. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SetConfig

- **RPC:** `ai.bale.pushak.Push/SetConfig`
- **Purpose:** Set Config through ai.bale.pushak.Push. Registers and manages push-notification delivery.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.pushak.Push/SetConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## UnregisterAllPushCredentials

- **RPC:** `ai.bale.pushak.Push/UnregisterAllPushCredentials`
- **Purpose:** Unregister All Push Credentials through ai.bale.pushak.Push. Registers and manages push-notification delivery.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.pushak.Push/UnregisterAllPushCredentials` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## UnregisterGooglePush

- **RPC:** `ai.bale.pushak.Push/UnregisterGooglePush`
- **Purpose:** Unregister Google Push through ai.bale.pushak.Push. Registers and manages push-notification delivery.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.pushak.Push/UnregisterGooglePush` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
