# bale.abacus.v1.Abacus

Bale Web 5.11.0 build 189009 — 9 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## EnableShowReactionFlag

- **RPC:** `bale.abacus.v1.Abacus/EnableShowReactionFlag`
- **Purpose:** Enable Show Reaction Flag through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/EnableShowReactionFlag` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetMessageReactionsList

- **RPC:** `bale.abacus.v1.Abacus/GetMessageReactionsList`
- **Purpose:** Get Message Reactions List through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/GetMessageReactionsList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 4 | `code` | `string` | code. |
| 5 | `page` | `int32` | page. |
| 6 | `limit` | `int32` | Maximum number of results requested. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetMessagesReactions

- **RPC:** `bale.abacus.v1.Abacus/GetMessagesReactions`
- **Purpose:** Get Messages Reactions through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/GetMessagesReactions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 3 | `originPeer` | `message (L0)` | origin Peer. |
| 5 | `source` | `int32` | source. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetMessagesViews

- **RPC:** `bale.abacus.v1.Abacus/GetMessagesViews`
- **Purpose:** Get Messages Views through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/GetMessagesViews` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 3 | `increment` | `bool` | increment. |
| 5 | `source` | `int32` | source. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetShowReactionFlag

- **RPC:** `bale.abacus.v1.Abacus/GetShowReactionFlag`
- **Purpose:** Get Show Reaction Flag through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/GetShowReactionFlag` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadReactions

- **RPC:** `bale.abacus.v1.Abacus/LoadReactions`
- **Purpose:** Load Reactions through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/LoadReactions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 3 | `ignoreCountViews` | `bool` | ignore Count Views. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MessageReactionsRead

- **RPC:** `bale.abacus.v1.Abacus/MessageReactionsRead`
- **Purpose:** Message Reactions Read through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/MessageReactionsRead` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `messageId` | `message (vzI)` | message Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MessageRemoveReaction

- **RPC:** `bale.abacus.v1.Abacus/MessageRemoveReaction`
- **Purpose:** Message Remove Reaction through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/MessageRemoveReaction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `code` | `string` | code. |
| 4 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 5 | `source` | `int32` | source. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MessageSetReaction

- **RPC:** `bale.abacus.v1.Abacus/MessageSetReaction`
- **Purpose:** Message Set Reaction through bale.abacus.v1.Abacus. Provides message reactions and reaction lists.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.abacus.v1.Abacus/MessageSetReaction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `code` | `string` | code. |
| 4 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 5 | `source` | `int32` | source. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
