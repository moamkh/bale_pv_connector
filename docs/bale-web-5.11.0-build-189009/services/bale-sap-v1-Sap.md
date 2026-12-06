# bale.sap.v1.Sap

Bale Web 5.11.0 build 189009 — 15 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddDestinationCards

- **RPC:** `bale.sap.v1.Sap/AddDestinationCards`
- **Purpose:** Add Destination Cards through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/AddDestinationCards` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## AddNewCards

- **RPC:** `bale.sap.v1.Sap/AddNewCards`
- **Purpose:** Add New Cards through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/AddNewCards` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## DeliverOtp

- **RPC:** `bale.sap.v1.Sap/DeliverOtp`
- **Purpose:** Deliver Otp through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/DeliverOtp` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardId` | `string` | card Id. |
| 2 | `destinationPan` | `string` | destination Pan. |
| 3 | `amount` | `int32` | amount. |
| 4 | `accessAddress` | `string` | access Address. |
| 5 | `approvalCode` | `string` | approval Code. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## EditCardExpirationDate

- **RPC:** `bale.sap.v1.Sap/EditCardExpirationDate`
- **Purpose:** Edit Card Expiration Date through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/EditCardExpirationDate` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardId` | `string` | card Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## EnrollNewCard

- **RPC:** `bale.sap.v1.Sap/EnrollNewCard`
- **Purpose:** Enroll New Card through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/EnrollNewCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `origin` | `message (hU)` | origin. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetCards

- **RPC:** `bale.sap.v1.Sap/GetCards`
- **Purpose:** Get Cards through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/GetCards` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetDefaultCard

- **RPC:** `bale.sap.v1.Sap/GetDefaultCard`
- **Purpose:** Get Default Card through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/GetDefaultCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetDestinationCardInfo

- **RPC:** `bale.sap.v1.Sap/GetDestinationCardInfo`
- **Purpose:** Get Destination Card Info through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/GetDestinationCardInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardId` | `string` | card Id. |
| 2 | `destinationPan` | `string` | destination Pan. |
| 3 | `amount` | `int32` | amount. |
| 4 | `sourceAddress` | `string` | source Address. |
| 5 | `localize` | `int32` | localize. |
| 6 | `targetUserId` | `message (as)` | target User Id. |
| 7 | `messageData` | `message (J2R)` | message Data. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetDestinationCards

- **RPC:** `bale.sap.v1.Sap/GetDestinationCards`
- **Purpose:** Get Destination Cards through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/GetDestinationCards` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## ReactivateApp

- **RPC:** `bale.sap.v1.Sap/ReactivateApp`
- **Purpose:** Reactivate App through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/ReactivateApp` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## RemoveCard

- **RPC:** `bale.sap.v1.Sap/RemoveCard`
- **Purpose:** Remove Card through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/RemoveCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardId` | `string` | card Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## RemoveDefaultCard

- **RPC:** `bale.sap.v1.Sap/RemoveDefaultCard`
- **Purpose:** Remove Default Card through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/RemoveDefaultCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## RemoveDestinationCards

- **RPC:** `bale.sap.v1.Sap/RemoveDestinationCards`
- **Purpose:** Remove Destination Cards through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/RemoveDestinationCards` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## SetDefaultCard

- **RPC:** `bale.sap.v1.Sap/SetDefaultCard`
- **Purpose:** Set Default Card through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/SetDefaultCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardId` | `string` | card Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## TransferMoneyByCard

- **RPC:** `bale.sap.v1.Sap/TransferMoneyByCard`
- **Purpose:** Transfer Money By Card through bale.sap.v1.Sap. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.sap.v1.Sap/TransferMoneyByCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `cardId` | `string` | card Id. |
| 2 | `transferCode` | `int64` | transfer Code. |
| 3 | `destinationPan` | `string` | destination Pan. |
| 4 | `amount` | `int32` | amount. |
| 5 | `pin` | `string` | pin. |
| 6 | `cvv2` | `string` | cvv2. |
| 7 | `expiryDate` | `string` | expiry Date. |
| 8 | `sourceAddress` | `string` | source Address. |
| 9 | `localize` | `int32` | localize. |
| 10 | `approvalCode` | `string` | approval Code. |
| 11 | `encryptedTransferInfo` | `message (hU)` | encrypted Transfer Info. |
| 12 | `messageData` | `message (J2R)` | message Data. |
| 13 | `targetUserId` | `message (as)` | target User Id. |
| 14 | `description` | `message (hU)` | description. |
| 15 | `ramzToken` | `message (hU)` | ramz Token. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.
