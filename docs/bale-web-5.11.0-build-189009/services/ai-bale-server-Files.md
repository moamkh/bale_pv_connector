# ai.bale.server.Files

Bale Web 5.11.0 build 189009 — 8 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## FileUploadCancel

- **RPC:** `ai.bale.server.Files/FileUploadCancel`
- **Purpose:** File Upload Cancel through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/FileUploadCancel` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `file` | `message (KC)` | file. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetFileHashes

- **RPC:** `ai.bale.server.Files/GetFileHashes`
- **Purpose:** Get File Hashes through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetFileHashes` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `file` | `message (KC)` | file. |
| 2 | `offset` | `int64` | Pagination or history offset. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetNasimFilePublicUrl

- **RPC:** `ai.bale.server.Files/GetNasimFilePublicUrl`
- **Purpose:** Get Nasim File Public Url through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetNasimFilePublicUrl` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (xM)` | Target user, group, channel, or bot peer object. |
| 2 | `file` | `message (KC)` | file. |
| 3 | `filename` | `optional wrapper (hU)` | filename. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetNasimFileUploadResume

- **RPC:** `ai.bale.server.Files/GetNasimFileUploadResume`
- **Purpose:** Get Nasim File Upload Resume through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetNasimFileUploadResume` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `file` | `message (KC)` | file. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetNasimFileUploadUrl

- **RPC:** `ai.bale.server.Files/GetNasimFileUploadUrl`
- **Purpose:** Get Nasim File Upload Url through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetNasimFileUploadUrl` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `expectedSize` | `int32` | expected Size. |
| 2 | `crc` | `int64` | crc. |
| 3 | `uid` | `int64` | Numeric user or peer identifier. |
| 4 | `name` | `string` | Display name. |
| 5 | `mimeType` | `string` | mime Type. |
| 6 | `exPeer` | `message (Cu)` | ex Peer. |
| 7 | `sendType` | `message (Eb)` | send Type. |
| 8 | `chunkSize` | `int64` | chunk Size. |
| 9 | `compressedSize` | `int32` | compressed Size. |
| 10 | `fileKind` | `int32` | file Kind. |
| 11 | `temporaryLifetimeDays` | `int32` | temporary Lifetime Days. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetNasimFileUrl

- **RPC:** `ai.bale.server.Files/GetNasimFileUrl`
- **Purpose:** Get Nasim File Url through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetNasimFileUrl` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `file` | `message (KC)` | file. |
| 2 | `ciphertext` | `bool` | ciphertext. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetNasimFileUrls

- **RPC:** `ai.bale.server.Files/GetNasimFileUrls`
- **Purpose:** Get Nasim File Urls through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetNasimFileUrls` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `files` | `repeated message (KC)` | files. |
| 2 | `ciphertext` | `bool` | ciphertext. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetUploadLimits

- **RPC:** `ai.bale.server.Files/GetUploadLimits`
- **Purpose:** Get Upload Limits through ai.bale.server.Files. Resolves upload/download metadata and file URLs.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /ai.bale.server.Files/GetUploadLimits` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
