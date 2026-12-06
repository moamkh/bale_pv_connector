# bale.timche.v1.Timche

Bale Web 5.11.0 build 189009 — 5 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AskBotReviewCallback

- **RPC:** `bale.timche.v1.Timche/AskBotReviewCallback`
- **Purpose:** Ask Bot Review Callback through bale.timche.v1.Timche. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.timche.v1.Timche/AskBotReviewCallback` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botId` | `int32` | bot Id. |
| 2 | `payload` | `string` | payload. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetBotPage

- **RPC:** `bale.timche.v1.Timche/GetBotPage`
- **Purpose:** Get Bot Page through bale.timche.v1.Timche. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.timche.v1.Timche/GetBotPage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botId` | `int32` | bot Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetHomePage

- **RPC:** `bale.timche.v1.Timche/GetHomePage`
- **Purpose:** Get Home Page through bale.timche.v1.Timche. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.timche.v1.Timche/GetHomePage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetSectionPage

- **RPC:** `bale.timche.v1.Timche/GetSectionPage`
- **Purpose:** Get Section Page through bale.timche.v1.Timche. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.timche.v1.Timche/GetSectionPage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `sectionId` | `int32` | section Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SubmitReview

- **RPC:** `bale.timche.v1.Timche/SubmitReview`
- **Purpose:** Submit Review through bale.timche.v1.Timche. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.timche.v1.Timche/SubmitReview` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botId` | `int32` | bot Id. |
| 2 | `rating` | `optional wrapper (as)` | rating. |
| 3 | `comment` | `optional wrapper (hU)` | comment. |
| 4 | `payload` | `optional wrapper (hU)` | payload. |
| 5 | `origin` | `int32` | origin. |
| 6 | `language` | `optional wrapper (hU)` | BCP-style client language code, for example fa or en. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
