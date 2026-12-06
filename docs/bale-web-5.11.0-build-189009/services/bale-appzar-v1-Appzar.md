# bale.appzar.v1.Appzar

Bale Web 5.11.0 build 189009 — 3 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## GetMenuButton

- **RPC:** `bale.appzar.v1.Appzar/GetMenuButton`
- **Purpose:** Get Menu Button through bale.appzar.v1.Appzar. Provides bot/mini-app integration and menu buttons.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.appzar.v1.Appzar/GetMenuButton` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## GetMiniAppUrl

- **RPC:** `bale.appzar.v1.Appzar/GetMiniAppUrl`
- **Purpose:** Get Mini App Url through bale.appzar.v1.Appzar. Provides bot/mini-app integration and menu buttons.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.appzar.v1.Appzar/GetMiniAppUrl` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |
| 2 | `screenMode` | `int32` | screen Mode. |
| 3 | `themeParams` | `message (AB)` | theme Params. |
| 4 | `main` | `message (QH)` | main. |
| 5 | `menuButton` | `message (GX)` | menu Button. |
| 6 | `keyboardButton` | `message (Eh)` | keyboard Button. |
| 7 | `directLink` | `message (Sq)` | direct Link. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## InvokeCustomMethod

- **RPC:** `bale.appzar.v1.Appzar/InvokeCustomMethod`
- **Purpose:** Invoke Custom Method through bale.appzar.v1.Appzar. Provides bot/mini-app integration and menu buttons.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.appzar.v1.Appzar/InvokeCustomMethod` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `botUserId` | `int32` | bot User Id. |
| 2 | `method` | `string` | method. |
| 3 | `params` | `string` | params. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
