# bale.kifpool.v1.Kifpool

Bale Web 5.11.0 build 189009 — 29 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## CashOut

- **RPC:** `bale.kifpool.v1.Kifpool/CashOut`
- **Purpose:** Cash Out through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CashOut` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `requestId` | `string` | request Id. |
| 2 | `token` | `string` | token. |
| 3 | `amount` | `int64` | amount. |
| 4 | `account` | `optional wrapper (hU)` | account. |
| 5 | `pan` | `optional wrapper (hU)` | pan. |
| 6 | `iban` | `optional wrapper (hU)` | iban. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## Charge

- **RPC:** `bale.kifpool.v1.Kifpool/Charge`
- **Purpose:** Charge through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/Charge` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `paymentToken` | `string` | payment Token. |
| 2 | `referenceNo` | `int64` | reference No. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CheckChargePermission

- **RPC:** `bale.kifpool.v1.Kifpool/CheckChargePermission`
- **Purpose:** Check Charge Permission through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CheckChargePermission` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `paymentToken` | `string` | payment Token. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CreateKifpool

- **RPC:** `bale.kifpool.v1.Kifpool/CreateKifpool`
- **Purpose:** Create Kifpool through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CreateKifpool` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `nationalId` | `optional wrapper (hU)` | national Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CryptoCashOut

- **RPC:** `bale.kifpool.v1.Kifpool/CryptoCashOut`
- **Purpose:** Crypto Cash Out through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CryptoCashOut` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `requestId` | `string` | request Id. |
| 2 | `amount` | `int64` | amount. |
| 3 | `account` | `optional wrapper (hU)` | account. |
| 4 | `pan` | `optional wrapper (hU)` | pan. |
| 5 | `pocketType` | `int32` | pocket Type. |
| 6 | `isMerchant` | `optional wrapper (_t)` | is Merchant. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CryptoInvoice

- **RPC:** `bale.kifpool.v1.Kifpool/CryptoInvoice`
- **Purpose:** Crypto Invoice through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CryptoInvoice` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `pageSize` | `int32` | page Size. |
| 3 | `pageNumber` | `int32` | page Number. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CryptoPurchase

- **RPC:** `bale.kifpool.v1.Kifpool/CryptoPurchase`
- **Purpose:** Crypto Purchase through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CryptoPurchase` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int32` | amount. |
| 2 | `srcToken` | `string` | src Token. |
| 3 | `dstToken` | `string` | dst Token. |
| 4 | `description` | `string` | description. |
| 5 | `terminalId` | `string` | terminal Id. |
| 6 | `bornaTrxId` | `string` | borna Trx Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CryptoRefund

- **RPC:** `bale.kifpool.v1.Kifpool/CryptoRefund`
- **Purpose:** Crypto Refund through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CryptoRefund` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `amount` | `int64` | amount. |
| 3 | `approvalCode` | `int64` | approval Code. |
| 4 | `trxRefSrc` | `string` | trx Ref Src. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## CryptoTransfer

- **RPC:** `bale.kifpool.v1.Kifpool/CryptoTransfer`
- **Purpose:** Crypto Transfer through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/CryptoTransfer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int64` | amount. |
| 2 | `srcToken` | `string` | src Token. |
| 3 | `dstToken` | `string` | dst Token. |
| 4 | `description` | `optional wrapper (hU)` | description. |
| 5 | `dstPhoneNo` | `optional wrapper (hU)` | dst Phone No. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## FeeInquiry

- **RPC:** `bale.kifpool.v1.Kifpool/FeeInquiry`
- **Purpose:** Fee Inquiry through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/FeeInquiry` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int64` | amount. |
| 2 | `transactionType` | `optional wrapper (as)` | transaction Type. |
| 3 | `pocketType` | `int32` | pocket Type. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetChargePaymentToken

- **RPC:** `bale.kifpool.v1.Kifpool/GetChargePaymentToken`
- **Purpose:** Get Charge Payment Token through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetChargePaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `amount` | `int64` | amount. |
| 3 | `callbackType` | `int32` | callback Type. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetCredit

- **RPC:** `bale.kifpool.v1.Kifpool/GetCredit`
- **Purpose:** Get Credit through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetCredit` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetCryptoChargePaymentToken

- **RPC:** `bale.kifpool.v1.Kifpool/GetCryptoChargePaymentToken`
- **Purpose:** Get Crypto Charge Payment Token through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetCryptoChargePaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `amount` | `int64` | amount. |
| 3 | `receiverId` | `string` | receiver Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetKifpoolOwner

- **RPC:** `bale.kifpool.v1.Kifpool/GetKifpoolOwner`
- **Purpose:** Get Kifpool Owner through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetKifpoolOwner` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `walletToken` | `string` | wallet Token. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetKifpoolPointBalance

- **RPC:** `bale.kifpool.v1.Kifpool/GetKifpoolPointBalance`
- **Purpose:** Get Kifpool Point Balance through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetKifpoolPointBalance` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetKifpoolPointDetails

- **RPC:** `bale.kifpool.v1.Kifpool/GetKifpoolPointDetails`
- **Purpose:** Get Kifpool Point Details through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetKifpoolPointDetails` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `count` | `int32` | count. |
| 3 | `page` | `int32` | page. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetKifpoolPointSummery

- **RPC:** `bale.kifpool.v1.Kifpool/GetKifpoolPointSummery`
- **Purpose:** Get Kifpool Point Summery through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetKifpoolPointSummery` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetKifpoolTransactionPoint

- **RPC:** `bale.kifpool.v1.Kifpool/GetKifpoolTransactionPoint`
- **Purpose:** Get Kifpool Transaction Point through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetKifpoolTransactionPoint` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionID` | `int32` | transaction ID. |
| 2 | `amount` | `int64` | amount. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetMyKifpools

- **RPC:** `bale.kifpool.v1.Kifpool/GetMyKifpools`
- **Purpose:** Get My Kifpools through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/GetMyKifpools` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `invocationSpot` | `optional wrapper (hU)` | invocation Spot. |
| 2 | `pocketType` | `int32` | pocket Type. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## Invoice

- **RPC:** `bale.kifpool.v1.Kifpool/Invoice`
- **Purpose:** Invoice through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/Invoice` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `pageSize` | `int32` | page Size. |
| 3 | `pageNumber` | `int32` | page Number. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## PayForMessage

- **RPC:** `bale.kifpool.v1.Kifpool/PayForMessage`
- **Purpose:** Pay For Message through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/PayForMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int64` | amount. |
| 2 | `chargeAmount` | `int64` | charge Amount. |
| 3 | `message` | `message (J2R)` | Message object or message content being operated on. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## Purchase

- **RPC:** `bale.kifpool.v1.Kifpool/Purchase`
- **Purpose:** Purchase through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/Purchase` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int64` | amount. |
| 2 | `dstToken` | `string` | dst Token. |
| 3 | `srcToken` | `string` | src Token. |
| 4 | `description` | `string` | description. |
| 5 | `useCredit` | `message (Ci)` | use Credit. |
| 6 | `couponId` | `optional wrapper (as)` | coupon Id. |
| 7 | `terminalNo` | `optional wrapper (hU)` | terminal No. |
| 8 | `stan` | `optional wrapper (j1)` | stan. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## PurchaseMessage

- **RPC:** `bale.kifpool.v1.Kifpool/PurchaseMessage`
- **Purpose:** Purchase Message through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/PurchaseMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `historyId` | `message (J2R)` | history Id. |
| 3 | `amount` | `message (j1)` | amount. |
| 4 | `description` | `optional wrapper (hU)` | description. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## PurchaseMessageWithCharge

- **RPC:** `bale.kifpool.v1.Kifpool/PurchaseMessageWithCharge`
- **Purpose:** Purchase Message With Charge through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/PurchaseMessageWithCharge` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `historyId` | `message (J2R)` | history Id. |
| 3 | `amount` | `message (j1)` | amount. |
| 4 | `description` | `optional wrapper (hU)` | description. |
| 5 | `chargeAmount` | `int64` | charge Amount. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## PurchaseWithCharge

- **RPC:** `bale.kifpool.v1.Kifpool/PurchaseWithCharge`
- **Purpose:** Purchase With Charge through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/PurchaseWithCharge` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int64` | amount. |
| 2 | `dstToken` | `string` | dst Token. |
| 3 | `srcToken` | `string` | src Token. |
| 4 | `description` | `string` | description. |
| 5 | `chargeAmount` | `int64` | charge Amount. |
| 6 | `useCredit` | `message (Ci)` | use Credit. |
| 7 | `couponId` | `optional wrapper (as)` | coupon Id. |
| 8 | `terminalNo` | `optional wrapper (hU)` | terminal No. |
| 9 | `stan` | `optional wrapper (j1)` | stan. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## Transfer

- **RPC:** `bale.kifpool.v1.Kifpool/Transfer`
- **Purpose:** Transfer through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/Transfer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `sourceToken` | `string` | source Token. |
| 2 | `destinationToken` | `optional wrapper (hU)` | destination Token. |
| 3 | `destinationPhone` | `optional wrapper (hU)` | destination Phone. |
| 4 | `destinationUserid` | `optional wrapper (as)` | destination Userid. |
| 5 | `amount` | `int64` | amount. |
| 6 | `description` | `optional wrapper (hU)` | description. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## UpgradeKifpool

- **RPC:** `bale.kifpool.v1.Kifpool/UpgradeKifpool`
- **Purpose:** Upgrade Kifpool through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/UpgradeKifpool` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `nationalId` | `optional wrapper (hU)` | national Id. |
| 3 | `cardNo` | `optional wrapper (hU)` | card No. |
| 4 | `accountNo` | `optional wrapper (hU)` | account No. |
| 5 | `remainReferenceNumber` | `string` | remain Reference Number. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## VerifyCashOutKifpool

- **RPC:** `bale.kifpool.v1.Kifpool/VerifyCashOutKifpool`
- **Purpose:** Verify Cash Out Kifpool through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/VerifyCashOutKifpool` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## VerifyPurchaseMessage

- **RPC:** `bale.kifpool.v1.Kifpool/VerifyPurchaseMessage`
- **Purpose:** Verify Purchase Message through bale.kifpool.v1.Kifpool. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.kifpool.v1.Kifpool/VerifyPurchaseMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `historyId` | `message (J2R)` | history Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.
