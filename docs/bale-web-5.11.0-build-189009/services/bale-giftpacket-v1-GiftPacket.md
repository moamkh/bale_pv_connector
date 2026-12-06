# bale.giftpacket.v1.GiftPacket

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## OpenGiftPacket

- **RPC:** `bale.giftpacket.v1.GiftPacket/OpenGiftPacket`
- **Purpose:** Open Gift Packet through bale.giftpacket.v1.GiftPacket. Creates, sends, opens, and queries gift packets.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.giftpacket.v1.GiftPacket/OpenGiftPacket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `msgIdentifier` | `message (J2R)` | msg Identifier. |
| 2 | `receiverWalletId` | `string` | receiver Wallet Id. |
| 3 | `pageNo` | `optional wrapper (as)` | page No. |
| 4 | `orderType` | `int32` | order Type. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## SendGiftPacketWithWallet

- **RPC:** `bale.giftpacket.v1.GiftPacket/SendGiftPacketWithWallet`
- **Purpose:** Send Gift Packet With Wallet through bale.giftpacket.v1.GiftPacket. Creates, sends, opens, and queries gift packets.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.giftpacket.v1.GiftPacket/SendGiftPacketWithWallet` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `randomId` | `int64` | random Id. |
| 3 | `message` | `message (kkU)` | Message object or message content being operated on. |
| 4 | `sourceWalletId` | `string` | source Wallet Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
