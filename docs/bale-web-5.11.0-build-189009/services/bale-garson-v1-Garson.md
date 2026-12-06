# bale.garson.v1.Garson

Bale Web 5.11.0 build 189009 — 12 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## EditCustomServices

- **RPC:** `bale.garson.v1.Garson/EditCustomServices`
- **Purpose:** Edit Custom Services through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/EditCustomServices` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetAdvertisementBot

- **RPC:** `bale.garson.v1.Garson/GetAdvertisementBot`
- **Purpose:** Get Advertisement Bot through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetAdvertisementBot` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetBotBanners

- **RPC:** `bale.garson.v1.Garson/GetBotBanners`
- **Purpose:** Get Bot Banners through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetBotBanners` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetBotsByCategory

- **RPC:** `bale.garson.v1.Garson/GetBotsByCategory`
- **Purpose:** Get Bots By Category through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetBotsByCategory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |
| 2 | `pagination` | `message (Zx)` | pagination. |

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetCategorizedBots

- **RPC:** `bale.garson.v1.Garson/GetCategorizedBots`
- **Purpose:** Get Categorized Bots through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetCategorizedBots` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetCustomServices

- **RPC:** `bale.garson.v1.Garson/GetCustomServices`
- **Purpose:** Get Custom Services through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetCustomServices` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetRecommendedBots

- **RPC:** `bale.garson.v1.Garson/GetRecommendedBots`
- **Purpose:** Get Recommended Bots through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetRecommendedBots` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botId` | `int32` | bot Id. |
| 2 | `pagination` | `message (Zx)` | pagination. |

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetRecommendedServices

- **RPC:** `bale.garson.v1.Garson/GetRecommendedServices`
- **Purpose:** Get Recommended Services through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetRecommendedServices` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetServices

- **RPC:** `bale.garson.v1.Garson/GetServices`
- **Purpose:** Get Services through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetServices` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `version` | `int32` | version. |

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetTrendBots

- **RPC:** `bale.garson.v1.Garson/GetTrendBots`
- **Purpose:** Get Trend Bots through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetTrendBots` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## GetUserRepeatedBots

- **RPC:** `bale.garson.v1.Garson/GetUserRepeatedBots`
- **Purpose:** Get User Repeated Bots through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/GetUserRepeatedBots` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.

## SearchServices

- **RPC:** `bale.garson.v1.Garson/SearchServices`
- **Purpose:** Search Services through bale.garson.v1.Garson. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.garson.v1.Garson/SearchServices` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `optional wrapper (hU)` | Search text. |
| 2 | `language` | `optional wrapper (hU)` | BCP-style client language code, for example fa or en. |
| 3 | `source` | `int32` | source. |

**Evidence:** `5644.983b5601e2.js` — client protobuf descriptor and request encoder.
