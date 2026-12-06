# bale.balebank.v1.GoldWallet

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetBalance

- **RPC:** `bale.balebank.v1.GoldWallet/GetBalance`
- **Purpose:** Get Balance through bale.balebank.v1.GoldWallet. Provides gold-wallet balances and transactions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.balebank.v1.GoldWallet/GetBalance` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `8854.67da921521.js` — client protobuf descriptor and request encoder.

## GetFixIncomeBalance

- **RPC:** `bale.balebank.v1.GoldWallet/GetFixIncomeBalance`
- **Purpose:** Get Fix Income Balance through bale.balebank.v1.GoldWallet. Provides gold-wallet balances and transactions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.balebank.v1.GoldWallet/GetFixIncomeBalance` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `8854.67da921521.js` — client protobuf descriptor and request encoder.
