# bale.bank.v1.Bank

Bale Web 5.11.0 build 189009 — 16 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## BuyFastCharge

- **RPC:** `bale.bank.v1.Bank/BuyFastCharge`
- **Purpose:** Buy Fast Charge through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/BuyFastCharge` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `amount` | `int64` | amount. |
| 2 | `phoneNumber` | `optional wrapper (hU)` | Phone number in international numeric form, including country code. |
| 3 | `operator` | `int32` | operator. |
| 4 | `chargeType` | `int32` | charge Type. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetCardRemain

- **RPC:** `bale.bank.v1.Bank/GetCardRemain`
- **Purpose:** Get Card Remain through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetCardRemain` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardNumber` | `string` | card Number. |
| 2 | `cvv2` | `string` | cvv2. |
| 3 | `expireDate` | `string` | expire Date. |
| 4 | `pin2` | `string` | pin2. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetCardTransferToken

- **RPC:** `bale.bank.v1.Bank/GetCardTransferToken`
- **Purpose:** Get Card Transfer Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetCardTransferToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerUserId` | `optional wrapper (as)` | peer User Id. |
| 2 | `msgRid` | `message (j1)` | msg Rid. |
| 3 | `description` | `optional wrapper (hU)` | description. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetOTPToken

- **RPC:** `bale.bank.v1.Bank/GetOTPToken`
- **Purpose:** Get OTP Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetOTPToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardNumberStartingSix` | `string` | card Number Starting Six. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetOTPTokenV2

- **RPC:** `bale.bank.v1.Bank/GetOTPTokenV2`
- **Purpose:** Get OTP Token V2 through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetOTPTokenV2` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `messagePeer` | `message (xM)` | message Peer. |
| 2 | `msgRid` | `int64` | msg Rid. |
| 3 | `msgDate` | `int64` | msg Date. |
| 4 | `peerUserId` | `optional wrapper (as)` | peer User Id. |
| 5 | `cardNumberStartingSix` | `string` | card Number Starting Six. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetOrganizationPaymentToken

- **RPC:** `bale.bank.v1.Bank/GetOrganizationPaymentToken`
- **Purpose:** Get Organization Payment Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetOrganizationPaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `organizationId` | `string` | organization Id. |
| 2 | `invoiceId` | `string` | invoice Id. |
| 3 | `amount` | `int64` | amount. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetPSProxyPaymentToken

- **RPC:** `bale.bank.v1.Bank/GetPSProxyPaymentToken`
- **Purpose:** Get PS Proxy Payment Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetPSProxyPaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `paymentAmount` | `int64` | payment Amount. |
| 2 | `msg` | `message (J2R)` | msg. |
| 3 | `description` | `optional wrapper (hU)` | description. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetPSProxyToken

- **RPC:** `bale.bank.v1.Bank/GetPSProxyToken`
- **Purpose:** Get PS Proxy Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetPSProxyToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetPayMoneyRequestToken

- **RPC:** `bale.bank.v1.Bank/GetPayMoneyRequestToken`
- **Purpose:** Get Pay Money Request Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetPayMoneyRequestToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `messagePeer` | `message (xM)` | message Peer. |
| 2 | `msgRid` | `int64` | msg Rid. |
| 3 | `msgDate` | `int64` | msg Date. |
| 4 | `recipient` | `int32` | recipient. |
| 5 | `description` | `optional wrapper (hU)` | description. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetPaymentToken

- **RPC:** `bale.bank.v1.Bank/GetPaymentToken`
- **Purpose:** Get Payment Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetPaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `msg` | `message (J2R)` | msg. |
| 2 | `description` | `optional wrapper (hU)` | description. |
| 3 | `amount` | `optional wrapper (as)` | amount. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetPayvandCardList

- **RPC:** `bale.bank.v1.Bank/GetPayvandCardList`
- **Purpose:** Get Payvand Card List through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetPayvandCardList` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetRecentCharges

- **RPC:** `bale.bank.v1.Bank/GetRecentCharges`
- **Purpose:** Get Recent Charges through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetRecentCharges` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetRemainToken

- **RPC:** `bale.bank.v1.Bank/GetRemainToken`
- **Purpose:** Get Remain Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetRemainToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardNumberStartingSix` | `string` | card Number Starting Six. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetSadadPSPPaymentToken

- **RPC:** `bale.bank.v1.Bank/GetSadadPSPPaymentToken`
- **Purpose:** Get Sadad PSP Payment Token through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetSadadPSPPaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `msg` | `message (J2R)` | msg. |
| 2 | `paymentAmount` | `int64` | payment Amount. |
| 3 | `description` | `optional wrapper (hU)` | description. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetTokenInvoice

- **RPC:** `bale.bank.v1.Bank/GetTokenInvoice`
- **Purpose:** Get Token Invoice through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GetTokenInvoice` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `service` | `int32` | service. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GrantBankiAccess

- **RPC:** `bale.bank.v1.Bank/GrantBankiAccess`
- **Purpose:** Grant Banki Access through bale.bank.v1.Bank. Provides cards, transfers, bills, and banking operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.bank.v1.Bank/GrantBankiAccess` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `bot` | `message (Uw)` | bot. |
| 2 | `serviceKey` | `string` | service Key. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
