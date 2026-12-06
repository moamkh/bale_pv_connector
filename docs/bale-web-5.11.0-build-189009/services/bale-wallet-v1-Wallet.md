# bale.wallet.v1.Wallet

Bale Web 5.11.0 build 189009 — 12 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## ActivateWallet

- **RPC:** `bale.wallet.v1.Wallet/ActivateWallet`
- **Purpose:** Activate Wallet through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/ActivateWallet` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `nationalId` | `string` | national Id. |
| 2 | `isAutoActivated` | `optional wrapper (_t)` | is Auto Activated. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## CashOutFromWallet

- **RPC:** `bale.wallet.v1.Wallet/CashOutFromWallet`
- **Purpose:** Cash Out From Wallet through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/CashOutFromWallet` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `amount` | `int64` | amount. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetMyWallets

- **RPC:** `bale.wallet.v1.Wallet/GetMyWallets`
- **Purpose:** Get My Wallets through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/GetMyWallets` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetPaymentTokenByCard

- **RPC:** `bale.wallet.v1.Wallet/GetPaymentTokenByCard`
- **Purpose:** Get Payment Token By Card through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/GetPaymentTokenByCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `targetWallet` | `string` | target Wallet. |
| 2 | `amount` | `int64` | amount. |
| 3 | `regarding` | `optional wrapper (hU)` | regarding. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetWalletChargeToken

- **RPC:** `bale.wallet.v1.Wallet/GetWalletChargeToken`
- **Purpose:** Get Wallet Charge Token through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/GetWalletChargeToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `walletId` | `string` | wallet Id. |
| 2 | `amount` | `int64` | amount. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetWalletContracts

- **RPC:** `bale.wallet.v1.Wallet/GetWalletContracts`
- **Purpose:** Get Wallet Contracts through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/GetWalletContracts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetWalletInvoice

- **RPC:** `bale.wallet.v1.Wallet/GetWalletInvoice`
- **Purpose:** Get Wallet Invoice through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/GetWalletInvoice` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `walletId` | `string` | wallet Id. |
| 2 | `pageNumber` | `optional wrapper (as)` | page Number. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## PayByWallet

- **RPC:** `bale.wallet.v1.Wallet/PayByWallet`
- **Purpose:** Pay By Wallet through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/PayByWallet` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `sourceWallet` | `string` | source Wallet. |
| 2 | `targetWallet` | `string` | target Wallet. |
| 3 | `amount` | `int64` | amount. |
| 4 | `currency` | `int32` | currency. |
| 5 | `regarding` | `optional wrapper (hU)` | regarding. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## PayMoneyRequestByWallet

- **RPC:** `bale.wallet.v1.Wallet/PayMoneyRequestByWallet`
- **Purpose:** Pay Money Request By Wallet through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/PayMoneyRequestByWallet` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `sourceWalletId` | `string` | source Wallet Id. |
| 2 | `msg` | `message (J2R)` | msg. |
| 3 | `amount` | `message (j1)` | amount. |
| 4 | `regarding` | `optional wrapper (hU)` | regarding. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## VerifyCashOut

- **RPC:** `bale.wallet.v1.Wallet/VerifyCashOut`
- **Purpose:** Verify Cash Out through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/VerifyCashOut` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `walletId` | `string` | wallet Id. |
| 2 | `accountNo` | `string` | account No. |
| 3 | `nationalId` | `string` | national Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## VerifyPeer

- **RPC:** `bale.wallet.v1.Wallet/VerifyPeer`
- **Purpose:** Verify Peer through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/VerifyPeer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `targetPeer` | `message (xM)` | target Peer. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## VerifyQRCode

- **RPC:** `bale.wallet.v1.Wallet/VerifyQRCode`
- **Purpose:** Verify QR Code through bale.wallet.v1.Wallet. Provides wallet balances and wallet payment operations.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.wallet.v1.Wallet/VerifyQRCode` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `targetWalletId` | `string` | target Wallet Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
