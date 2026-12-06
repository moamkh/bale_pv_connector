# bale.charnet.v1.CharnetService

Bale Web 5.11.0 build 189009 — 10 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## BuyCharge

- **RPC:** `bale.charnet.v1.CharnetService/BuyCharge`
- **Purpose:** Buy Charge through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/BuyCharge` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `walletToken` | `string` | wallet Token. |
| 2 | `phoneNumber` | `string` | Phone number in international numeric form, including country code. |
| 3 | `amount` | `int64` | amount. |
| 4 | `operatorType` | `int32` | operator Type. |
| 5 | `remaining` | `message (j1)` | remaining. |
| 6 | `chargeType` | `int32` | charge Type. |
| 7 | `targetUserId` | `optional wrapper (as)` | target User Id. |
| 8 | `voucherId` | `optional wrapper (as)` | voucher Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## BuyInternetBundle

- **RPC:** `bale.charnet.v1.CharnetService/BuyInternetBundle`
- **Purpose:** Buy Internet Bundle through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/BuyInternetBundle` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `walletToken` | `string` | wallet Token. |
| 2 | `phoneNumber` | `string` | Phone number in international numeric form, including country code. |
| 3 | `bundleId` | `int64` | bundle Id. |
| 4 | `operatorType` | `int32` | operator Type. |
| 5 | `remaining` | `message (j1)` | remaining. |
| 6 | `targetUserId` | `optional wrapper (as)` | target User Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## DeleteRecentChargeOrder

- **RPC:** `bale.charnet.v1.CharnetService/DeleteRecentChargeOrder`
- **Purpose:** Delete Recent Charge Order through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/DeleteRecentChargeOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `accessHash` | `string` | Server-issued access value for the associated object. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## DeleteRecentInternetBundleOrder

- **RPC:** `bale.charnet.v1.CharnetService/DeleteRecentInternetBundleOrder`
- **Purpose:** Delete Recent Internet Bundle Order through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/DeleteRecentInternetBundleOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `orderId` | `int64` | order Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetInternetBundleList

- **RPC:** `bale.charnet.v1.CharnetService/GetInternetBundleList`
- **Purpose:** Get Internet Bundle List through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/GetInternetBundleList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `operatorType` | `int32` | operator Type. |
| 2 | `simCardType` | `int32` | sim Card Type. |
| 3 | `phoneNumber` | `string` | Phone number in international numeric form, including country code. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetInternetBundlePaymentToken

- **RPC:** `bale.charnet.v1.CharnetService/GetInternetBundlePaymentToken`
- **Purpose:** Get Internet Bundle Payment Token through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/GetInternetBundlePaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `operatorType` | `int32` | operator Type. |
| 2 | `bundleId` | `int64` | bundle Id. |
| 3 | `phoneNumber` | `string` | Phone number in international numeric form, including country code. |
| 4 | `targetUserId` | `optional wrapper (as)` | target User Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetRecentChargeOrders

- **RPC:** `bale.charnet.v1.CharnetService/GetRecentChargeOrders`
- **Purpose:** Get Recent Charge Orders through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/GetRecentChargeOrders` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `count` | `int32` | count. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetRecentInternetBundleOrders

- **RPC:** `bale.charnet.v1.CharnetService/GetRecentInternetBundleOrders`
- **Purpose:** Get Recent Internet Bundle Orders through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/GetRecentInternetBundleOrders` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `count` | `int32` | count. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetTopUpChargePaymentToken

- **RPC:** `bale.charnet.v1.CharnetService/GetTopUpChargePaymentToken`
- **Purpose:** Get Top Up Charge Payment Token through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/GetTopUpChargePaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `providerCode` | `string` | provider Code. |
| 2 | `topupType` | `string` | topup Type. |
| 3 | `amount` | `int32` | amount. |
| 4 | `targetPhoneNumber` | `string` | target Phone Number. |
| 5 | `targetUserId` | `optional wrapper (as)` | target User Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetVoucherChargePaymentToken

- **RPC:** `bale.charnet.v1.CharnetService/GetVoucherChargePaymentToken`
- **Purpose:** Get Voucher Charge Payment Token through bale.charnet.v1.CharnetService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.charnet.v1.CharnetService/GetVoucherChargePaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `providerCode` | `string` | provider Code. |
| 3 | `amount` | `int32` | amount. |
| 4 | `targetUserId` | `optional wrapper (as)` | target User Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.
