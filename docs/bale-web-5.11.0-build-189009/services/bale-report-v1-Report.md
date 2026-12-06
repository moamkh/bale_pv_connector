# bale.report.v1.Report

Bale Web 5.11.0 build 189009 — 2 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## ReportDismiss

- **RPC:** `bale.report.v1.Report/ReportDismiss`
- **Purpose:** Report Dismiss through bale.report.v1.Report. Reports abusive or otherwise inappropriate content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.report.v1.Report/ReportDismiss` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ReportInappropriateContent

- **RPC:** `bale.report.v1.Report/ReportInappropriateContent`
- **Purpose:** Report Inappropriate Content through bale.report.v1.Report. Reports abusive or otherwise inappropriate content.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.report.v1.Report/ReportInappropriateContent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `report` | `message (aU)` | report. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
