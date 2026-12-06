# bale.market.v1.Market

Bale Web 5.11.0 build 189009 — 26 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AcceptCampaignMarket

- **RPC:** `bale.market.v1.Market/AcceptCampaignMarket`
- **Purpose:** Accept Campaign Market through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/AcceptCampaignMarket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `marketId` | `int32` | market Id. |
| 2 | `isPermanent` | `bool` | is Permanent. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## AcceptMarketJoinRequest

- **RPC:** `bale.market.v1.Market/AcceptMarketJoinRequest`
- **Purpose:** Accept Market Join Request through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/AcceptMarketJoinRequest` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `marketPeerId` | `int32` | market Peer Id. |
| 2 | `requestId` | `int32` | request Id. |
| 3 | `displayName` | `string` | display Name. |
| 4 | `categoryId` | `int32` | category Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## CreateMarketJoinRequest

- **RPC:** `bale.market.v1.Market/CreateMarketJoinRequest`
- **Purpose:** Create Market Join Request through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/CreateMarketJoinRequest` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `marketPeerId` | `int32` | market Peer Id. |
| 2 | `displayName` | `string` | display Name. |
| 3 | `categoryId` | `int32` | category Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## CreateTag

- **RPC:** `bale.market.v1.Market/CreateTag`
- **Purpose:** Create Tag through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/CreateTag` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `title` | `string` | title. |
| 2 | `categoryId` | `int32` | category Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetCategoriesList

- **RPC:** `bale.market.v1.Market/GetCategoriesList`
- **Purpose:** Get Categories List through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetCategoriesList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |
| 2 | `level` | `message (as)` | level. |
| 3 | `includeSampleMarkets` | `message (Ci)` | include Sample Markets. |
| 4 | `version` | `message (as)` | version. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetCategoryMarkets

- **RPC:** `bale.market.v1.Market/GetCategoryMarkets`
- **Purpose:** Get Category Markets through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetCategoryMarkets` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |
| 3 | `version` | `int32` | version. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetCategoryProducts

- **RPC:** `bale.market.v1.Market/GetCategoryProducts`
- **Purpose:** Get Category Products through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetCategoryProducts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |
| 3 | `version` | `int32` | version. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetIndexedProducts

- **RPC:** `bale.market.v1.Market/GetIndexedProducts`
- **Purpose:** Get Indexed Products through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetIndexedProducts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `startDate` | `int64` | start Date. |
| 2 | `endDate` | `int64` | end Date. |
| 3 | `categoryId` | `int32` | category Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetMarket

- **RPC:** `bale.market.v1.Market/GetMarket`
- **Purpose:** Get Market through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetMarket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `int32` | peer Id. |
| 2 | `nickName` | `string` | nick Name. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetMarketJoinRequests

- **RPC:** `bale.market.v1.Market/GetMarketJoinRequests`
- **Purpose:** Get Market Join Requests through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetMarketJoinRequests` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetMarketsPendingJoinRequest

- **RPC:** `bale.market.v1.Market/GetMarketsPendingJoinRequest`
- **Purpose:** Get Markets Pending Join Request through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetMarketsPendingJoinRequest` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetNumberOfSales

- **RPC:** `bale.market.v1.Market/GetNumberOfSales`
- **Purpose:** Get Number Of Sales through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetNumberOfSales` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetOnboardingStatus

- **RPC:** `bale.market.v1.Market/GetOnboardingStatus`
- **Purpose:** Get Onboarding Status through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetOnboardingStatus` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetPendingCampaignMarkets

- **RPC:** `bale.market.v1.Market/GetPendingCampaignMarkets`
- **Purpose:** Get Pending Campaign Markets through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetPendingCampaignMarkets` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetStores

- **RPC:** `bale.market.v1.Market/GetStores`
- **Purpose:** Get Stores through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetStores` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `version` | `int32` | version. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetTags

- **RPC:** `bale.market.v1.Market/GetTags`
- **Purpose:** Get Tags through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetTopMarkets

- **RPC:** `bale.market.v1.Market/GetTopMarkets`
- **Purpose:** Get Top Markets through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetTopMarkets` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ratingType` | `int32` | rating Type. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetYaldaStores

- **RPC:** `bale.market.v1.Market/GetYaldaStores`
- **Purpose:** Get Yalda Stores through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/GetYaldaStores` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `version` | `int32` | version. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## RejectCampaignMarket

- **RPC:** `bale.market.v1.Market/RejectCampaignMarket`
- **Purpose:** Reject Campaign Market through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/RejectCampaignMarket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `marketId` | `int32` | market Id. |
| 2 | `isPermanent` | `bool` | is Permanent. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## RejectMarketJoinRequest

- **RPC:** `bale.market.v1.Market/RejectMarketJoinRequest`
- **Purpose:** Reject Market Join Request through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/RejectMarketJoinRequest` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `marketPeerId` | `int32` | market Peer Id. |
| 2 | `rejectCause` | `int32` | reject Cause. |
| 3 | `requestId` | `int32` | request Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SetGenericDeepLinks

- **RPC:** `bale.market.v1.Market/SetGenericDeepLinks`
- **Purpose:** Set Generic Deep Links through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/SetGenericDeepLinks` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SetMarketBanners

- **RPC:** `bale.market.v1.Market/SetMarketBanners`
- **Purpose:** Set Market Banners through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/SetMarketBanners` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SetOnboardingData

- **RPC:** `bale.market.v1.Market/SetOnboardingData`
- **Purpose:** Set Onboarding Data through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/SetOnboardingData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `gender` | `int32` | gender. |
| 3 | `isSkipped` | `optional wrapper (_t)` | is Skipped. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SetPopularSearches

- **RPC:** `bale.market.v1.Market/SetPopularSearches`
- **Purpose:** Set Popular Searches through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/SetPopularSearches` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SubmitMarketFeedback

- **RPC:** `bale.market.v1.Market/SubmitMarketFeedback`
- **Purpose:** Submit Market Feedback through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/SubmitMarketFeedback` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `rate` | `int32` | rate. |
| 2 | `userOpinion` | `message (hU)` | user Opinion. |
| 3 | `clientVersion` | `message (hU)` | client Version. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## UpdateMarketInfo

- **RPC:** `bale.market.v1.Market/UpdateMarketInfo`
- **Purpose:** Update Market Info through bale.market.v1.Market. Provides marketplace and shopping functionality.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.market.v1.Market/UpdateMarketInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `int32` | peer Id. |
| 2 | `displayName` | `optional wrapper (hU)` | display Name. |
| 3 | `primaryCategoryId` | `optional wrapper (as)` | primary Category Id. |
| 4 | `isBanned` | `optional wrapper (_t)` | is Banned. |
| 5 | `isActive` | `optional wrapper (_t)` | is Active. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
