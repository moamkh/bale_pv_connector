# bale.ketf.v1.Ketf

Bale Web 5.11.0 build 189009 — 13 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetBotGroupPermissions

- **RPC:** `bale.ketf.v1.Ketf/GetBotGroupPermissions`
- **Purpose:** Get Bot Group Permissions through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetBotGroupPermissions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |
| 2 | `groupId` | `int32` | group Id. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetBotInfo

- **RPC:** `bale.ketf.v1.Ketf/GetBotInfo`
- **Purpose:** Get Bot Info through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetBotInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetBotWhiteList

- **RPC:** `bale.ketf.v1.Ketf/GetBotWhiteList`
- **Purpose:** Get Bot White List through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetBotWhiteList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetBots

- **RPC:** `bale.ketf.v1.Ketf/GetBots`
- **Purpose:** Get Bots through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetBots` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagination` | `message (jq)` | pagination. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetInlineBotResults

- **RPC:** `bale.ketf.v1.Ketf/GetInlineBotResults`
- **Purpose:** Get Inline Bot Results through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetInlineBotResults` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `query` | `string` | Search text. |
| 2 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 3 | `botUserId` | `int32` | bot User Id. |
| 4 | `offset` | `string` | Pagination or history offset. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetPaymentDetails

- **RPC:** `bale.ketf.v1.Ketf/GetPaymentDetails`
- **Purpose:** Get Payment Details through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetPaymentDetails` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `purchaseMessageId` | `message (J2R)` | purchase Message Id. |
| 2 | `invoiceIdentifier` | `message (zy)` | invoice Identifier. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetUserContext

- **RPC:** `bale.ketf.v1.Ketf/GetUserContext`
- **Purpose:** Get User Context through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetUserContext` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## GetWebappHash

- **RPC:** `bale.ketf.v1.Ketf/GetWebappHash`
- **Purpose:** Get Webapp Hash through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/GetWebappHash` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |
| 2 | `data` | `string` | data. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## InvokeCustomAction

- **RPC:** `bale.ketf.v1.Ketf/InvokeCustomAction`
- **Purpose:** Invoke Custom Action through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/InvokeCustomAction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `messageId` | `message (vzI)` | message Id. |
| 3 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |
| 4 | `openDialogAction` | `message (ez)` | open Dialog Action. |
| 5 | `done` | `message (gp)` | done. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## SendAuthenticatedInlineCallBackData

- **RPC:** `bale.ketf.v1.Ketf/SendAuthenticatedInlineCallBackData`
- **Purpose:** Send Authenticated Inline Call Back Data through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/SendAuthenticatedInlineCallBackData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `templateMessageId` | `message (J2R)` | template Message Id. |
| 2 | `data` | `optional wrapper (hU)` | data. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## SendInlineCallBackData

- **RPC:** `bale.ketf.v1.Ketf/SendInlineCallBackData`
- **Purpose:** Send Inline Call Back Data through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/SendInlineCallBackData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `historyMessageIdentifier` | `message (J2R)` | history Message Identifier. |
| 2 | `data` | `optional wrapper (hU)` | data. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## SendInlineCallback

- **RPC:** `bale.ketf.v1.Ketf/SendInlineCallback`
- **Purpose:** Send Inline Callback through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/SendInlineCallback` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `messageId` | `message (vzI)` | message Id. |
| 3 | `data` | `optional wrapper (hU)` | data. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.

## SendMiniAppData

- **RPC:** `bale.ketf.v1.Ketf/SendMiniAppData`
- **Purpose:** Send Mini App Data through bale.ketf.v1.Ketf. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.ketf.v1.Ketf/SendMiniAppData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |
| 2 | `queryId` | `optional wrapper (hU)` | query Id. |
| 3 | `data` | `optional wrapper (hU)` | data. |
| 4 | `buttonText` | `optional wrapper (hU)` | button Text. |

**Evidence:** `4.8426df3fac.js` — client protobuf descriptor and request encoder.
