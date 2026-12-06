# bale.poll.v1.Poll

Bale Web 5.11.0 build 189009 — 5 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## ClosePoll

- **RPC:** `bale.poll.v1.Poll/ClosePoll`
- **Purpose:** Close Poll through bale.poll.v1.Poll. Creates and manages polls and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.poll.v1.Poll/ClosePoll` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pollId` | `int64` | poll Id. |

**Evidence:** `MainRoutes.cc0e32f0e4.js` — client protobuf descriptor and request encoder.

## CreatePoll

- **RPC:** `bale.poll.v1.Poll/CreatePoll`
- **Purpose:** Create Poll through bale.poll.v1.Poll. Creates and manages polls and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.poll.v1.Poll/CreatePoll` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pollMessage` | `message (vKv)` | poll Message. |
| 2 | `createAt` | `int64` | create At. |
| 3 | `expeer` | `message (Cu)` | expeer. |

**Evidence:** `MainRoutes.cc0e32f0e4.js` — client protobuf descriptor and request encoder.

## GetFullPollResult

- **RPC:** `bale.poll.v1.Poll/GetFullPollResult`
- **Purpose:** Get Full Poll Result through bale.poll.v1.Poll. Creates and manages polls and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.poll.v1.Poll/GetFullPollResult` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pollId` | `int64` | poll Id. |

**Evidence:** `MainRoutes.cc0e32f0e4.js` — client protobuf descriptor and request encoder.

## GetPollResults

- **RPC:** `bale.poll.v1.Poll/GetPollResults`
- **Purpose:** Get Poll Results through bale.poll.v1.Poll. Creates and manages polls and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.poll.v1.Poll/GetPollResults` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `MainRoutes.cc0e32f0e4.js` — client protobuf descriptor and request encoder.

## Vote

- **RPC:** `bale.poll.v1.Poll/Vote`
- **Purpose:** Vote through bale.poll.v1.Poll. Creates and manages polls and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.poll.v1.Poll/Vote` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pollId` | `int64` | poll Id. |
| 2 | `isRetract` | `bool` | is Retract. |
| 3 | `voteAt` | `int64` | vote At. |

**Evidence:** `MainRoutes.cc0e32f0e4.js` — client protobuf descriptor and request encoder.
