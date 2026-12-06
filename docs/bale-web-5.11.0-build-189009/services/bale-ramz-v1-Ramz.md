# bale.ramz.v1.Ramz

Bale Web 5.11.0 build 189009 — 6 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## CheckPassword

- **RPC:** `bale.ramz.v1.Ramz/CheckPassword`
- **Purpose:** Check Password through bale.ramz.v1.Ramz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ramz.v1.Ramz/CheckPassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `password` | `string` | password. |
| 2 | `servicesType` | `int32` | services Type. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## CheckPasswordSet

- **RPC:** `bale.ramz.v1.Ramz/CheckPasswordSet`
- **Purpose:** Check Password Set through bale.ramz.v1.Ramz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ramz.v1.Ramz/CheckPasswordSet` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## DeletePassword

- **RPC:** `bale.ramz.v1.Ramz/DeletePassword`
- **Purpose:** Delete Password through bale.ramz.v1.Ramz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ramz.v1.Ramz/DeletePassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `otp` | `int32` | otp. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ForgetPassword

- **RPC:** `bale.ramz.v1.Ramz/ForgetPassword`
- **Purpose:** Forget Password through bale.ramz.v1.Ramz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ramz.v1.Ramz/ForgetPassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SendOTP

- **RPC:** `bale.ramz.v1.Ramz/SendOTP`
- **Purpose:** Send OTP through bale.ramz.v1.Ramz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ramz.v1.Ramz/SendOTP` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SetPassword

- **RPC:** `bale.ramz.v1.Ramz/SetPassword`
- **Purpose:** Set Password through bale.ramz.v1.Ramz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ramz.v1.Ramz/SetPassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `password` | `string` | password. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
