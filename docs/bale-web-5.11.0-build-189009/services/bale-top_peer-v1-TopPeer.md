# bale.top_peer.v1.TopPeer

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetTopPeer

- **RPC:** `bale.top_peer.v1.TopPeer/GetTopPeer`
- **Purpose:** Get Top Peer through bale.top_peer.v1.TopPeer. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.top_peer.v1.TopPeer/GetTopPeer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## RemovePeer

- **RPC:** `bale.top_peer.v1.TopPeer/RemovePeer`
- **Purpose:** Remove Peer through bale.top_peer.v1.TopPeer. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.top_peer.v1.TopPeer/RemovePeer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
