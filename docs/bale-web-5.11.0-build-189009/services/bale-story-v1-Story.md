# bale.story.v1.Story

Bale Web 5.11.0 build 189009 — 23 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddBotStory

- **RPC:** `bale.story.v1.Story/AddBotStory`
- **Purpose:** Add Bot Story through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/AddBotStory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 5 | `expirationType` | `int32` | expiration Type. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## AddChannelStory

- **RPC:** `bale.story.v1.Story/AddChannelStory`
- **Purpose:** Add Channel Story through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/AddChannelStory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 3 | `hasReply` | `bool` | has Reply. |
| 5 | `expirationType` | `int32` | expiration Type. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## AddStory

- **RPC:** `bale.story.v1.Story/AddStory`
- **Purpose:** Add Story through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/AddStory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 11 | `expirationType` | `int32` | expiration Type. |
| 12 | `exceptionType` | `int32` | exception Type. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## CanAddBotStory

- **RPC:** `bale.story.v1.Story/CanAddBotStory`
- **Purpose:** Can Add Bot Story through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/CanAddBotStory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## CheckLinkValidity

- **RPC:** `bale.story.v1.Story/CheckLinkValidity`
- **Purpose:** Check Link Validity through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/CheckLinkValidity` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `link` | `string` | link. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetAllStories

- **RPC:** `bale.story.v1.Story/GetAllStories`
- **Purpose:** Get All Stories through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetAllStories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `optimization` | `int32` | optimization. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetBotStories

- **RPC:** `bale.story.v1.Story/GetBotStories`
- **Purpose:** Get Bot Stories through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetBotStories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetChannelStories

- **RPC:** `bale.story.v1.Story/GetChannelStories`
- **Purpose:** Get Channel Stories through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetChannelStories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetDefaultStoryBackgrounds

- **RPC:** `bale.story.v1.Story/GetDefaultStoryBackgrounds`
- **Purpose:** Get Default Story Backgrounds through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetDefaultStoryBackgrounds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetMostPopularStories

- **RPC:** `bale.story.v1.Story/GetMostPopularStories`
- **Purpose:** Get Most Popular Stories through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetMostPopularStories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `getSpecialStories` | `optional wrapper (_t)` | get Special Stories. |
| 2 | `optimization` | `int32` | optimization. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetStories

- **RPC:** `bale.story.v1.Story/GetStories`
- **Purpose:** Get Stories through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetStories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `getUnmutual` | `optional wrapper (_t)` | get Unmutual. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetStoriesByList

- **RPC:** `bale.story.v1.Story/GetStoriesByList`
- **Purpose:** Get Stories By List through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetStoriesByList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeers` | `repeated message (Cu)` | ex Peers. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetStoryById

- **RPC:** `bale.story.v1.Story/GetStoryById`
- **Purpose:** Get Story By Id through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetStoryById` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `storyId` | `string` | story Id. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetStoryReactionEmojis

- **RPC:** `bale.story.v1.Story/GetStoryReactionEmojis`
- **Purpose:** Get Story Reaction Emojis through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetStoryReactionEmojis` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetStoryWidgets

- **RPC:** `bale.story.v1.Story/GetStoryWidgets`
- **Purpose:** Get Story Widgets through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetStoryWidgets` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `storyId` | `string` | story Id. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetUserPrivacyConfig

- **RPC:** `bale.story.v1.Story/GetUserPrivacyConfig`
- **Purpose:** Get User Privacy Config through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetUserPrivacyConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetUserStoryConfig

- **RPC:** `bale.story.v1.Story/GetUserStoryConfig`
- **Purpose:** Get User Story Config through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetUserStoryConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetViewers

- **RPC:** `bale.story.v1.Story/GetViewers`
- **Purpose:** Get Viewers through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetViewers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `storyId` | `string` | story Id. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## GetViewersCount

- **RPC:** `bale.story.v1.Story/GetViewersCount`
- **Purpose:** Get Viewers Count through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/GetViewersCount` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `storyId` | `string` | story Id. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## ReactToStory

- **RPC:** `bale.story.v1.Story/ReactToStory`
- **Purpose:** React To Story through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/ReactToStory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `storyId` | `string` | story Id. |
| 2 | `reaction` | `string` | reaction. |
| 3 | `type` | `int32` | type. |
| 4 | `reactionType` | `int32` | reaction Type. |
| 5 | `reactionText` | `optional wrapper (hU)` | reaction Text. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## RemoveStory

- **RPC:** `bale.story.v1.Story/RemoveStory`
- **Purpose:** Remove Story through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/RemoveStory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `storyId` | `string` | story Id. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## SetUserPrivacyConfig

- **RPC:** `bale.story.v1.Story/SetUserPrivacyConfig`
- **Purpose:** Set User Privacy Config through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/SetUserPrivacyConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.

## SetUserStoryConfig

- **RPC:** `bale.story.v1.Story/SetUserStoryConfig`
- **Purpose:** Set User Story Config through bale.story.v1.Story. Loads, publishes, and manages stories and story visibility.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.story.v1.Story/SetUserStoryConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `setType` | `int32` | set Type. |
| 3 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `story.edfee4eef6.js` — client protobuf descriptor and request encoder.
