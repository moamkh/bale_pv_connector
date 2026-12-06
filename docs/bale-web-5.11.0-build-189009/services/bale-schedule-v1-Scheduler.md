# bale.schedule.v1.Scheduler

Bale Web 5.11.0 build 189009 — 6 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## ExecuteTaskNow

- **RPC:** `bale.schedule.v1.Scheduler/ExecuteTaskNow`
- **Purpose:** Execute Task Now through bale.schedule.v1.Scheduler. Manages scheduled messages and scheduled tasks.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.schedule.v1.Scheduler/ExecuteTaskNow` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `taskID` | `int64` | task ID. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## ListTasks

- **RPC:** `bale.schedule.v1.Scheduler/ListTasks`
- **Purpose:** List Tasks through bale.schedule.v1.Scheduler. Manages scheduled messages and scheduled tasks.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.schedule.v1.Scheduler/ListTasks` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `type` | `int32` | type. |
| 3 | `status` | `int32` | status. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## PeersWithScheduleTask

- **RPC:** `bale.schedule.v1.Scheduler/PeersWithScheduleTask`
- **Purpose:** Peers With Schedule Task through bale.schedule.v1.Scheduler. Manages scheduled messages and scheduled tasks.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.schedule.v1.Scheduler/PeersWithScheduleTask` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## ReScheduleTask

- **RPC:** `bale.schedule.v1.Scheduler/ReScheduleTask`
- **Purpose:** Re Schedule Task through bale.schedule.v1.Scheduler. Manages scheduled messages and scheduled tasks.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.schedule.v1.Scheduler/ReScheduleTask` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `taskID` | `int64` | task ID. |
| 3 | `payload` | `message (Q_)` | payload. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## ScheduleTask

- **RPC:** `bale.schedule.v1.Scheduler/ScheduleTask`
- **Purpose:** Schedule Task through bale.schedule.v1.Scheduler. Manages scheduled messages and scheduled tasks.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.schedule.v1.Scheduler/ScheduleTask` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 3 | `payload` | `message (Q_)` | payload. |

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.

## UnScheduleTask

- **RPC:** `bale.schedule.v1.Scheduler/UnScheduleTask`
- **Purpose:** Un Schedule Task through bale.schedule.v1.Scheduler. Manages scheduled messages and scheduled tasks.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.schedule.v1.Scheduler/UnScheduleTask` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `modulesBuilder.a8039765e0.js` — client protobuf descriptor and request encoder.
