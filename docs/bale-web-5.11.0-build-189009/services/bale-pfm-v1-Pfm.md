# bale.pfm.v1.Pfm

Bale Web 5.11.0 build 189009 — 14 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddDetailToTransaction

- **RPC:** `bale.pfm.v1.Pfm/AddDetailToTransaction`
- **Purpose:** Add Detail To Transaction through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/AddDetailToTransaction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `message (xZ)` | id. |
| 2 | `detail` | `string` | detail. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## AddTransactionTags

- **RPC:** `bale.pfm.v1.Pfm/AddTransactionTags`
- **Purpose:** Add Transaction Tags through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/AddTransactionTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `message (xZ)` | id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## AddUserTags

- **RPC:** `bale.pfm.v1.Pfm/AddUserTags`
- **Purpose:** Add User Tags through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/AddUserTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `tags` | `repeated message (qp)` | tags. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## FilterTaggedTransactions

- **RPC:** `bale.pfm.v1.Pfm/FilterTaggedTransactions`
- **Purpose:** Filter Tagged Transactions through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/FilterTaggedTransactions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ids` | `repeated message (xZ)` | ids. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetSubTransactions

- **RPC:** `bale.pfm.v1.Pfm/GetSubTransactions`
- **Purpose:** Get Sub Transactions through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/GetSubTransactions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionId` | `message (xZ)` | transaction Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetTransactionTags

- **RPC:** `bale.pfm.v1.Pfm/GetTransactionTags`
- **Purpose:** Get Transaction Tags through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/GetTransactionTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `message (xZ)` | id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetUserAccounts

- **RPC:** `bale.pfm.v1.Pfm/GetUserAccounts`
- **Purpose:** Get User Accounts through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/GetUserAccounts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetUserTags

- **RPC:** `bale.pfm.v1.Pfm/GetUserTags`
- **Purpose:** Get User Tags through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/GetUserTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `getUserTagType` | `int32` | get User Tag Type. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## LoadTransactions

- **RPC:** `bale.pfm.v1.Pfm/LoadTransactions`
- **Purpose:** Load Transactions through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/LoadTransactions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `accountNumber` | `int64` | account Number. |
| 2 | `startDate` | `message (j1)` | start Date. |
| 3 | `endDate` | `message (j1)` | end Date. |
| 4 | `transactionType` | `int32` | transaction Type. |
| 6 | `limit` | `int32` | Maximum number of results requested. |
| 7 | `loadMoreState` | `message (hU)` | load More State. |
| 8 | `loadMode` | `int32` | load Mode. |
| 9 | `userTagType` | `int32` | user Tag Type. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## LoadTransactionsByIDs

- **RPC:** `bale.pfm.v1.Pfm/LoadTransactionsByIDs`
- **Purpose:** Load Transactions By I Ds through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/LoadTransactionsByIDs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionIds` | `repeated message (xZ)` | transaction Ids. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## RemoveTransaction

- **RPC:** `bale.pfm.v1.Pfm/RemoveTransaction`
- **Purpose:** Remove Transaction through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/RemoveTransaction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionIds` | `repeated message (xZ)` | transaction Ids. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## RemoveTransactionTags

- **RPC:** `bale.pfm.v1.Pfm/RemoveTransactionTags`
- **Purpose:** Remove Transaction Tags through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/RemoveTransactionTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `message (xZ)` | id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## RemoveUserTags

- **RPC:** `bale.pfm.v1.Pfm/RemoveUserTags`
- **Purpose:** Remove User Tags through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/RemoveUserTags` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `tags` | `repeated message (qp)` | tags. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## ReviveTransaction

- **RPC:** `bale.pfm.v1.Pfm/ReviveTransaction`
- **Purpose:** Revive Transaction through bale.pfm.v1.Pfm. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pfm.v1.Pfm/ReviveTransaction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionId` | `message (xZ)` | transaction Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.
