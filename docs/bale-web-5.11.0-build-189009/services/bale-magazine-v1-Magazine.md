# bale.magazine.v1.Magazine

Bale Web 5.11.0 build 189009 — 8 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetMessageUpvoters

- **RPC:** `bale.magazine.v1.Magazine/GetMessageUpvoters`
- **Purpose:** Get Message Upvoters through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/GetMessageUpvoters` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `loadMoreState` | `optional wrapper (vt)` | load More State. |
| 2 | `message` | `message (J2R)` | Message object or message content being operated on. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## GetMyUpvotes

- **RPC:** `bale.magazine.v1.Magazine/GetMyUpvotes`
- **Purpose:** Get My Upvotes through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/GetMyUpvotes` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## GetSimilarPosts

- **RPC:** `bale.magazine.v1.Magazine/GetSimilarPosts`
- **Purpose:** Get Similar Posts through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/GetSimilarPosts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `message` | `message (J2R)` | Message object or message content being operated on. |
| 2 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## LoadCategories

- **RPC:** `bale.magazine.v1.Magazine/LoadCategories`
- **Purpose:** Load Categories through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/LoadCategories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## LoadCategoryFeedMessages

- **RPC:** `bale.magazine.v1.Magazine/LoadCategoryFeedMessages`
- **Purpose:** Load Category Feed Messages through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/LoadCategoryFeedMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |
| 2 | `loadMoreState` | `optional wrapper (vt)` | load More State. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## RevokeUpvotedPost

- **RPC:** `bale.magazine.v1.Magazine/RevokeUpvotedPost`
- **Purpose:** Revoke Upvoted Post through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/RevokeUpvotedPost` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `message` | `message (J2R)` | Message object or message content being operated on. |
| 2 | `albumId` | `message (j1)` | album Id. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## SetPostInterest

- **RPC:** `bale.magazine.v1.Magazine/SetPostInterest`
- **Purpose:** Set Post Interest through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/SetPostInterest` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `message` | `message (J2R)` | Message object or message content being operated on. |
| 2 | `interest` | `int32` | interest. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.

## UpvotePost

- **RPC:** `bale.magazine.v1.Magazine/UpvotePost`
- **Purpose:** Upvote Post through bale.magazine.v1.Magazine. Provides the magazine feed, categories, posts, comments, and votes.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.magazine.v1.Magazine/UpvotePost` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `message` | `message (J2R)` | Message object or message content being operated on. |
| 2 | `albumId` | `message (j1)` | album Id. |

**Evidence:** `flow.19b42dc9c1.js` — client protobuf descriptor and request encoder.
