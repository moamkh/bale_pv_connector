# bale.balebank.v1.GoldGiftPacket

Bale Web 5.11.0 build 189009 — 3 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetWinnerIDs

- **RPC:** `bale.balebank.v1.GoldGiftPacket/GetWinnerIDs`
- **Purpose:** Get Winner I Ds through bale.balebank.v1.GoldGiftPacket. Provides gold-denominated gift packets.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.balebank.v1.GoldGiftPacket/GetWinnerIDs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `giftPacketId` | `int64` | gift Packet Id. |

**Evidence:** `8854.67da921521.js` — client protobuf descriptor and request encoder.

## OpenGoldGiftPacket

- **RPC:** `bale.balebank.v1.GoldGiftPacket/OpenGoldGiftPacket`
- **Purpose:** Open Gold Gift Packet through bale.balebank.v1.GoldGiftPacket. Provides gold-denominated gift packets.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.balebank.v1.GoldGiftPacket/OpenGoldGiftPacket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `giftPacketId` | `int64` | gift Packet Id. |

**Evidence:** `8854.67da921521.js` — client protobuf descriptor and request encoder.

## SendGoldGiftPacket

- **RPC:** `bale.balebank.v1.GoldGiftPacket/SendGoldGiftPacket`
- **Purpose:** Send Gold Gift Packet through bale.balebank.v1.GoldGiftPacket. Provides gold-denominated gift packets.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.balebank.v1.GoldGiftPacket/SendGoldGiftPacket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `amount` | `int64` | amount. |
| 3 | `count` | `int64` | count. |
| 4 | `description` | `string` | description. |
| 5 | `givingType` | `int32` | giving Type. |
| 6 | `randomId` | `int64` | random Id. |
| 7 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |

**Evidence:** `8854.67da921521.js` — client protobuf descriptor and request encoder.
