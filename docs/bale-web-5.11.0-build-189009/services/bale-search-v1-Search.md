# bale.search.v1.Search

Bale Web 5.11.0 build 189009 — 14 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetChannelTopHashtags

- **RPC:** `bale.search.v1.Search/GetChannelTopHashtags`
- **Purpose:** Get Channel Top Hashtags through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/GetChannelTopHashtags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## RecommendPeer

- **RPC:** `bale.search.v1.Search/RecommendPeer`
- **Purpose:** Recommend Peer through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/RecommendPeer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeerType` | `int32` | ex Peer Type. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchContent

- **RPC:** `bale.search.v1.Search/SearchContent`
- **Purpose:** Search Content through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchContent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (et)` | Search text. |
| 2 | `contentType` | `int32` | content Type. |
| 3 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchDialog

- **RPC:** `bale.search.v1.Search/SearchDialog`
- **Purpose:** Search Dialog through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchDialog` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (et)` | Search text. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchMarket

- **RPC:** `bale.search.v1.Search/SearchMarket`
- **Purpose:** Search Market through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchMarket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (et)` | Search text. |
| 2 | `withCategory` | `optional wrapper (_t)` | with Category. |
| 3 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchMarketPopular

- **RPC:** `bale.search.v1.Search/SearchMarketPopular`
- **Purpose:** Search Market Popular through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchMarketPopular` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchMedia

- **RPC:** `bale.search.v1.Search/SearchMedia`
- **Purpose:** Search Media through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchMedia` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (wu)` | Search text. |
| 2 | `date` | `message (j1)` | Message or object timestamp; message IDs commonly combine date with rid. |
| 4 | `loadMode` | `int32` | load Mode. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchMembers

- **RPC:** `bale.search.v1.Search/SearchMembers`
- **Purpose:** Search Members through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchMembers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (et)` | Search text. |
| 2 | `exPeer` | `message (Cu)` | ex Peer. |
| 3 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchMessageMore

- **RPC:** `bale.search.v1.Search/SearchMessageMore`
- **Purpose:** Search Message More through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchMessageMore` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `loadMoreState` | `optional wrapper (vt)` | load More State. |
| 2 | `query` | `message (wu)` | Search text. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchMessages

- **RPC:** `bale.search.v1.Search/SearchMessages`
- **Purpose:** Search Messages through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (wu)` | Search text. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchPeer

- **RPC:** `bale.search.v1.Search/SearchPeer`
- **Purpose:** Search Peer through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchPeer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `repeated message (wu)` | Search text. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchProduct

- **RPC:** `bale.search.v1.Search/SearchProduct`
- **Purpose:** Search Product through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchProduct` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (et)` | Search text. |
| 2 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SearchPublicContent

- **RPC:** `bale.search.v1.Search/SearchPublicContent`
- **Purpose:** Search Public Content through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/SearchPublicContent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `message (et)` | Search text. |
| 2 | `contentType` | `int32` | content Type. |
| 3 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## UpdateSearchContentClick

- **RPC:** `bale.search.v1.Search/UpdateSearchContentClick`
- **Purpose:** Update Search Content Click through bale.search.v1.Search. Searches messages, peers, contacts, and other indexed content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.search.v1.Search/UpdateSearchContentClick` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `messageId` | `message (J2R)` | message Id. |
| 2 | `searchTab` | `int32` | search Tab. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
