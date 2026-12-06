# bale.crowdfunding.v1.CrowdFunding

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetParticipants

- **RPC:** `bale.crowdfunding.v1.CrowdFunding/GetParticipants`
- **Purpose:** Get Participants through bale.crowdfunding.v1.CrowdFunding. Provides crowdfunding campaigns and contributions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.crowdfunding.v1.CrowdFunding/GetParticipants` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `messageId` | `message (J2R)` | message Id. |
| 3 | `limit` | `int32` | Maximum number of results requested. |
| 4 | `offset` | `int32` | Pagination or history offset. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.

## GetTotalPaidAmount

- **RPC:** `bale.crowdfunding.v1.CrowdFunding/GetTotalPaidAmount`
- **Purpose:** Get Total Paid Amount through bale.crowdfunding.v1.CrowdFunding. Provides crowdfunding campaigns and contributions.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.crowdfunding.v1.CrowdFunding/GetTotalPaidAmount` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `messageId` | `message (J2R)` | message Id. |

**Evidence:** `2315.0bcd968099.js` — client protobuf descriptor and request encoder.
