# bale.pishvaz.v1.Pishvaz

Bale Web 5.11.0 build 189009 — 3 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetMarketingToolsConfig

- **RPC:** `bale.pishvaz.v1.Pishvaz/GetMarketingToolsConfig`
- **Purpose:** Get Marketing Tools Config through bale.pishvaz.v1.Pishvaz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pishvaz.v1.Pishvaz/GetMarketingToolsConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `growth.432970163d.js` — client protobuf descriptor and request encoder.

## GetOnboardingPageData

- **RPC:** `bale.pishvaz.v1.Pishvaz/GetOnboardingPageData`
- **Purpose:** Get Onboarding Page Data through bale.pishvaz.v1.Pishvaz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pishvaz.v1.Pishvaz/GetOnboardingPageData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `growth.432970163d.js` — client protobuf descriptor and request encoder.

## SetMarketingToolAction

- **RPC:** `bale.pishvaz.v1.Pishvaz/SetMarketingToolAction`
- **Purpose:** Set Marketing Tool Action through bale.pishvaz.v1.Pishvaz. Supports the corresponding Bale Web feature.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.pishvaz.v1.Pishvaz/SetMarketingToolAction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |
| 2 | `actionType` | `int32` | action Type. |

**Evidence:** `growth.432970163d.js` — client protobuf descriptor and request encoder.
