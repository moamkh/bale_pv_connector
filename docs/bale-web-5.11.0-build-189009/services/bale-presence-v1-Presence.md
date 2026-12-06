# bale.presence.v1.Presence

Bale Web 5.11.0 build 189009 — 11 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetContactsPresences

- **RPC:** `bale.presence.v1.Presence/GetContactsPresences`
- **Purpose:** Get Contacts Presences through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/GetContactsPresences` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `limit` | `optional wrapper (as)` | Maximum number of results requested. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetGroupMembersPresences

- **RPC:** `bale.presence.v1.Presence/GetGroupMembersPresences`
- **Purpose:** Get Group Members Presences through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/GetGroupMembersPresences` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (wX)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetGroupOnlineCount

- **RPC:** `bale.presence.v1.Presence/GetGroupOnlineCount`
- **Purpose:** Get Group Online Count through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/GetGroupOnlineCount` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (wX)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetUsersPresence

- **RPC:** `bale.presence.v1.Presence/GetUsersPresence`
- **Purpose:** Get Users Presence through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/GetUsersPresence` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `doSubscribe` | `optional wrapper (_t)` | do Subscribe. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SetOnline

- **RPC:** `bale.presence.v1.Presence/SetOnline`
- **Purpose:** Set Online through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/SetOnline` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `isOnline` | `bool` | is Online. |
| 2 | `timeout` | `int64` | timeout. |
| 3 | `deviceType` | `int32` | device Type. |
| 4 | `deviceCategory` | `optional wrapper (hU)` | device Category. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StopTyping

- **RPC:** `bale.presence.v1.Presence/StopTyping`
- **Purpose:** Stop Typing through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **implemented**
- **Client assessment:** Uses the correct Presence service and peer/typingType fields.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/StopTyping` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `typingType` | `int32` | typing Type. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SubscribeFromGroupOnline

- **RPC:** `bale.presence.v1.Presence/SubscribeFromGroupOnline`
- **Purpose:** Subscribe From Group Online through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/SubscribeFromGroupOnline` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groups` | `repeated message (wX)` | groups. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SubscribeFromOnline

- **RPC:** `bale.presence.v1.Presence/SubscribeFromOnline`
- **Purpose:** Subscribe From Online through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/SubscribeFromOnline` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `users` | `repeated message (Uw)` | users. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SubscribeToGroupOnline

- **RPC:** `bale.presence.v1.Presence/SubscribeToGroupOnline`
- **Purpose:** Subscribe To Group Online through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/SubscribeToGroupOnline` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groups` | `repeated message (wX)` | groups. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SubscribeToOnline

- **RPC:** `bale.presence.v1.Presence/SubscribeToOnline`
- **Purpose:** Subscribe To Online through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/SubscribeToOnline` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `users` | `repeated message (Uw)` | users. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## Typing

- **RPC:** `bale.presence.v1.Presence/Typing`
- **Purpose:** Typing through bale.presence.v1.Presence. Reports online state, typing activity, and presence subscriptions.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.presence.v1.Presence/Typing` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 3 | `typingType` | `int32` | typing Type. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
