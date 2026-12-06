# bale.recommender.v1.Recommender

Bale Web 5.11.0 build 189009 — 4 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetChannelRecommendations

- **RPC:** `bale.recommender.v1.Recommender/GetChannelRecommendations`
- **Purpose:** Get Channel Recommendations through bale.recommender.v1.Recommender. Provides recommended content or peers.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.recommender.v1.Recommender/GetChannelRecommendations` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## GetGroupsRecommendation

- **RPC:** `bale.recommender.v1.Recommender/GetGroupsRecommendation`
- **Purpose:** Get Groups Recommendation through bale.recommender.v1.Recommender. Provides recommended content or peers.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.recommender.v1.Recommender/GetGroupsRecommendation` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `source` | `int32` | source. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## GetRelatedChannels

- **RPC:** `bale.recommender.v1.Recommender/GetRelatedChannels`
- **Purpose:** Get Related Channels through bale.recommender.v1.Recommender. Provides recommended content or peers.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.recommender.v1.Recommender/GetRelatedChannels` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## GetRelatedGroups

- **RPC:** `bale.recommender.v1.Recommender/GetRelatedGroups`
- **Purpose:** Get Related Groups through bale.recommender.v1.Recommender. Provides recommended content or peers.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.recommender.v1.Recommender/GetRelatedGroups` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.
