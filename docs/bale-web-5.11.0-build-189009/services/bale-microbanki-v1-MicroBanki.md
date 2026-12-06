# bale.microbanki.v1.MicroBanki

Bale Web 5.11.0 build 189009 — 3 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetBamServiceToken

- **RPC:** `bale.microbanki.v1.MicroBanki/GetBamServiceToken`
- **Purpose:** Get Bam Service Token through bale.microbanki.v1.MicroBanki. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.microbanki.v1.MicroBanki/GetBamServiceToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `service` | `int32` | service. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetMoneyRequestDetails

- **RPC:** `bale.microbanki.v1.MicroBanki/GetMoneyRequestDetails`
- **Purpose:** Get Money Request Details through bale.microbanki.v1.MicroBanki. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.microbanki.v1.MicroBanki/GetMoneyRequestDetails` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `message` | `message (J2R)` | Message object or message content being operated on. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetMoneyRequestPaymentList

- **RPC:** `bale.microbanki.v1.MicroBanki/GetMoneyRequestPaymentList`
- **Purpose:** Get Money Request Payment List through bale.microbanki.v1.MicroBanki. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.microbanki.v1.MicroBanki/GetMoneyRequestPaymentList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `message` | `message (J2R)` | Message object or message content being operated on. |
| 2 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.
