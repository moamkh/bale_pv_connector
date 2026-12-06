# bale.v1.Configs

Bale Web 5.11.0 build 189009 — 3 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## EditParameter

- **RPC:** `bale.v1.Configs/EditParameter`
- **Purpose:** Edit Parameter through bale.v1.Configs. Loads and changes client/server configuration parameters.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Configs/EditParameter` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `key` | `string` | key. |
| 2 | `value` | `optional wrapper (hU)` | value. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetInAppUpdate

- **RPC:** `bale.v1.Configs/GetInAppUpdate`
- **Purpose:** Get In App Update through bale.v1.Configs. Loads and changes client/server configuration parameters.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Configs/GetInAppUpdate` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetParameters

- **RPC:** `bale.v1.Configs/GetParameters`
- **Purpose:** Get Parameters through bale.v1.Configs. Loads and changes client/server configuration parameters.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Configs/GetParameters` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
