# bale.v1.Images

Bale Web 5.11.0 build 189009 — 11 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddGif

- **RPC:** `bale.v1.Images/AddGif`
- **Purpose:** Add Gif through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/AddGif` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `gif` | `message (KC)` | gif. |
| 2 | `thumb` | `bytes` | thumb. |
| 3 | `mimeType` | `message (hU)` | mime Type. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## AddStickerCollection

- **RPC:** `bale.v1.Images/AddStickerCollection`
- **Purpose:** Add Sticker Collection through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/AddStickerCollection` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |
| 2 | `accessHash` | `int64` | Server-issued access value for the associated object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## AddStickerPack

- **RPC:** `bale.v1.Images/AddStickerPack`
- **Purpose:** Add Sticker Pack through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/AddStickerPack` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetSavedGifs

- **RPC:** `bale.v1.Images/GetSavedGifs`
- **Purpose:** Get Saved Gifs through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/GetSavedGifs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `offset` | `message (hU)` | Pagination or history offset. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadOwnStickers

- **RPC:** `bale.v1.Images/LoadOwnStickers`
- **Purpose:** Load Own Stickers through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/LoadOwnStickers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `offset` | `message (hU)` | Pagination or history offset. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadStickerCollection

- **RPC:** `bale.v1.Images/LoadStickerCollection`
- **Purpose:** Load Sticker Collection through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/LoadStickerCollection` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |
| 2 | `accessHash` | `int64` | Server-issued access value for the associated object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadStickerWebps

- **RPC:** `bale.v1.Images/LoadStickerWebps`
- **Purpose:** Load Sticker Webps through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/LoadStickerWebps` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `collectionId` | `int32` | collection Id. |
| 2 | `collectionAccessHash` | `int64` | collection Access Hash. |
| 3 | `stickerIds` | `repeated int32` | sticker Ids. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## RemoveGif

- **RPC:** `bale.v1.Images/RemoveGif`
- **Purpose:** Remove Gif through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/RemoveGif` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `gif` | `message (KC)` | gif. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## RemoveStickerCollection

- **RPC:** `bale.v1.Images/RemoveStickerCollection`
- **Purpose:** Remove Sticker Collection through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/RemoveStickerCollection` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |
| 2 | `accessHash` | `int64` | Server-issued access value for the associated object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## RemoveStickerPack

- **RPC:** `bale.v1.Images/RemoveStickerPack`
- **Purpose:** Remove Sticker Pack through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/RemoveStickerPack` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UseGif

- **RPC:** `bale.v1.Images/UseGif`
- **Purpose:** Use Gif through bale.v1.Images. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.v1.Images/UseGif` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `gif` | `message (KC)` | gif. |
| 2 | `usedAt` | `int64` | used At. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
