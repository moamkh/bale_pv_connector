# bale.shared_media.v1.SharedMediaService

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetActiveSharedMedia

- **RPC:** `bale.shared_media.v1.SharedMediaService/GetActiveSharedMedia`
- **Purpose:** Get Active Shared Media through bale.shared_media.v1.SharedMediaService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.shared_media.v1.SharedMediaService/GetActiveSharedMedia` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## LoadMedia

- **RPC:** `bale.shared_media.v1.SharedMediaService/LoadMedia`
- **Purpose:** Load Media through bale.shared_media.v1.SharedMediaService. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.shared_media.v1.SharedMediaService/LoadMedia` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `date` | `message (j1)` | Message or object timestamp; message IDs commonly combine date with rid. |
| 3 | `contentType` | `int32` | content Type. |
| 4 | `loadMode` | `int32` | load Mode. |
| 5 | `minimumResults` | `int32` | minimum Results. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
