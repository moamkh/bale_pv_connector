# bale.meet.v1.Meet

Bale Web 5.11.0 build 189009 — 30 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AcceptCall

- **RPC:** `bale.meet.v1.Meet/AcceptCall`
- **Purpose:** Accept Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/AcceptCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `inviteEnable` | `message (Ci)` | invite Enable. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## AnswerCallJoinRequest

- **RPC:** `bale.meet.v1.Meet/AnswerCallJoinRequest`
- **Purpose:** Answer Call Join Request through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/AnswerCallJoinRequest` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `requesterIdentifier` | `string` | requester Identifier. |
| 3 | `isAllowed` | `bool` | is Allowed. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DeleteCallLogs

- **RPC:** `bale.meet.v1.Meet/DeleteCallLogs`
- **Purpose:** Delete Call Logs through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/DeleteCallLogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callIds` | `repeated message (j1)` | call Ids. |
| 2 | `all` | `bool` | all. |
| 3 | `invert` | `bool` | invert. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DeleteStream

- **RPC:** `bale.meet.v1.Meet/DeleteStream`
- **Purpose:** Delete Stream through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/DeleteStream` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `streamUser` | `message (Cu)` | stream User. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DiscardCall

- **RPC:** `bale.meet.v1.Meet/DiscardCall`
- **Purpose:** Discard Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/DiscardCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `duration` | `int32` | duration. |
| 3 | `reason` | `int32` | reason. |
| 4 | `type` | `int32` | type. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## FinishRtcStatsUpload

- **RPC:** `bale.meet.v1.Meet/FinishRtcStatsUpload`
- **Purpose:** Finish Rtc Stats Upload through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/FinishRtcStatsUpload` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `uploadKey` | `string` | upload Key. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GenerateCallLink

- **RPC:** `bale.meet.v1.Meet/GenerateCallLink`
- **Purpose:** Generate Call Link through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GenerateCallLink` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `isPublic` | `bool` | is Public. |
| 2 | `callId` | `message (j1)` | call Id. |
| 3 | `title` | `message (hU)` | title. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetCallLinkDetails

- **RPC:** `bale.meet.v1.Meet/GetCallLinkDetails`
- **Purpose:** Get Call Link Details through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GetCallLinkDetails` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `session` | `string` | session. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetCallLogs

- **RPC:** `bale.meet.v1.Meet/GetCallLogs`
- **Purpose:** Get Call Logs through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GetCallLogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pageNumber` | `message (j1)` | page Number. |
| 2 | `pageSize` | `message (j1)` | page Size. |
| 3 | `afterDate` | `message (j1)` | after Date. |
| 4 | `beforeDate` | `message (j1)` | before Date. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetCallState

- **RPC:** `bale.meet.v1.Meet/GetCallState`
- **Purpose:** Get Call State through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GetCallState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetGroupCall

- **RPC:** `bale.meet.v1.Meet/GetGroupCall`
- **Purpose:** Get Group Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GetGroupCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetOngoingCalls

- **RPC:** `bale.meet.v1.Meet/GetOngoingCalls`
- **Purpose:** Get Ongoing Calls through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GetOngoingCalls` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pageNumber` | `message (j1)` | page Number. |
| 2 | `pageSize` | `message (j1)` | page Size. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetWssURL

- **RPC:** `bale.meet.v1.Meet/GetWssURL`
- **Purpose:** Get Wss URL through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/GetWssURL` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## InviteToCall

- **RPC:** `bale.meet.v1.Meet/InviteToCall`
- **Purpose:** Invite To Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/InviteToCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## JoinGroupCall

- **RPC:** `bale.meet.v1.Meet/JoinGroupCall`
- **Purpose:** Join Group Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/JoinGroupCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `name` | `message (hU)` | Display name. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LeaveGroupCall

- **RPC:** `bale.meet.v1.Meet/LeaveGroupCall`
- **Purpose:** Leave Group Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/LeaveGroupCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `end` | `bool` | end. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MuteParticipant

- **RPC:** `bale.meet.v1.Meet/MuteParticipant`
- **Purpose:** Mute Participant through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/MuteParticipant` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `identity` | `string` | identity. |
| 3 | `trackId` | `string` | track Id. |
| 4 | `revokePublishPermission` | `bool` | revoke Publish Permission. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ReceiveCall

- **RPC:** `bale.meet.v1.Meet/ReceiveCall`
- **Purpose:** Receive Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/ReceiveCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## RemoveParticipant

- **RPC:** `bale.meet.v1.Meet/RemoveParticipant`
- **Purpose:** Remove Participant through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/RemoveParticipant` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `identity` | `string` | identity. |
| 3 | `blockFromCall` | `bool` | block From Call. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SendCallReaction

- **RPC:** `bale.meet.v1.Meet/SendCallReaction`
- **Purpose:** Send Call Reaction through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/SendCallReaction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `reaction` | `string` | reaction. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SetLinkTitle

- **RPC:** `bale.meet.v1.Meet/SetLinkTitle`
- **Purpose:** Set Link Title through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/SetLinkTitle` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `title` | `string` | title. |
| 2 | `callId` | `message (j1)` | call Id. |
| 3 | `linkUrl` | `message (hU)` | link Url. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StartCall

- **RPC:** `bale.meet.v1.Meet/StartCall`
- **Purpose:** Start Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/StartCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `video` | `bool` | video. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StartGroupCall

- **RPC:** `bale.meet.v1.Meet/StartGroupCall`
- **Purpose:** Start Group Call through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/StartGroupCall` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |
| 2 | `randomId` | `int64` | random Id. |
| 3 | `video` | `bool` | video. |
| 4 | `mode` | `int32` | mode. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StartRecording

- **RPC:** `bale.meet.v1.Meet/StartRecording`
- **Purpose:** Start Recording through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/StartRecording` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `layout` | `string` | layout. |
| 3 | `quality` | `int32` | quality. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StartRtcStatsUpload

- **RPC:** `bale.meet.v1.Meet/StartRtcStatsUpload`
- **Purpose:** Start Rtc Stats Upload through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/StartRtcStatsUpload` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `session` | `message (m2)` | session. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StartStream

- **RPC:** `bale.meet.v1.Meet/StartStream`
- **Purpose:** Start Stream through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/StartStream` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `streamUser` | `message (Cu)` | stream User. |
| 2 | `url` | `string` | url. |
| 3 | `rtmpServer` | `string` | rtmp Server. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## StopRecording

- **RPC:** `bale.meet.v1.Meet/StopRecording`
- **Purpose:** Stop Recording through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/StopRecording` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SubmitCallFeedback

- **RPC:** `bale.meet.v1.Meet/SubmitCallFeedback`
- **Purpose:** Submit Call Feedback through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/SubmitCallFeedback` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `rate` | `int32` | rate. |
| 3 | `userOpinion` | `message (hU)` | user Opinion. |
| 4 | `client` | `int32` | client. |
| 5 | `clientVersion` | `message (hU)` | client Version. |
| 7 | `isStream` | `message (Ci)` | is Stream. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## TakeCallAction

- **RPC:** `bale.meet.v1.Meet/TakeCallAction`
- **Purpose:** Take Call Action through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/TakeCallAction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `lowerHand` | `message (rc)` | lower Hand. |
| 3 | `raiseHand` | `message (y5)` | raise Hand. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UpdateLayout

- **RPC:** `bale.meet.v1.Meet/UpdateLayout`
- **Purpose:** Update Layout through bale.meet.v1.Meet. Provides voice/video meetings, calls, participants, and call links.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.meet.v1.Meet/UpdateLayout` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `callId` | `int64` | call Id. |
| 2 | `requestedLayout` | `string` | requested Layout. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
