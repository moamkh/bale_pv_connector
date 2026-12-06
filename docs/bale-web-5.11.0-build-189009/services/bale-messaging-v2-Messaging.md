# bale.messaging.v2.Messaging

Bale Web 5.11.0 build 189009 — 46 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## ArchiveDialogs

- **RPC:** `bale.messaging.v2.Messaging/ArchiveDialogs`
- **Purpose:** Archive Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ArchiveDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeers` | `repeated message (Cu)` | ex Peers. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ClearChat

- **RPC:** `bale.messaging.v2.Messaging/ClearChat`
- **Purpose:** Clear Chat through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ClearChat` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ClearTopic

- **RPC:** `bale.messaging.v2.Messaging/ClearTopic`
- **Purpose:** Clear Topic through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ClearTopic` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `topicId` | `message (vzI)` | topic Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## CreateReservedFolder

- **RPC:** `bale.messaging.v2.Messaging/CreateReservedFolder`
- **Purpose:** Create Reserved Folder through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/CreateReservedFolder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `folderId` | `int32` | Chat-folder identifier. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## CreateThread

- **RPC:** `bale.messaging.v2.Messaging/CreateThread`
- **Purpose:** Create Thread through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/CreateThread` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |
| 2 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 3 | `randomId` | `int64` | random Id. |
| 4 | `title` | `string` | title. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## CreateTopic

- **RPC:** `bale.messaging.v2.Messaging/CreateTopic`
- **Purpose:** Create Topic through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/CreateTopic` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `title` | `string` | title. |
| 3 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 4 | `emoji` | `string` | emoji. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DeleteChat

- **RPC:** `bale.messaging.v2.Messaging/DeleteChat`
- **Purpose:** Delete Chat through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/DeleteChat` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DeleteFolder

- **RPC:** `bale.messaging.v2.Messaging/DeleteFolder`
- **Purpose:** Delete Folder through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/DeleteFolder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `folderId` | `int32` | Chat-folder identifier. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DeleteMessage

- **RPC:** `bale.messaging.v2.Messaging/DeleteMessage`
- **Purpose:** Delete Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/DeleteMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rids` | `repeated int64` | rids. |
| 3 | `dates` | `message (LWL)` | dates. |
| 4 | `justMine` | `optional wrapper (_t)` | just Mine. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## DeleteTopic

- **RPC:** `bale.messaging.v2.Messaging/DeleteTopic`
- **Purpose:** Delete Topic through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/DeleteTopic` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `topicId` | `message (vzI)` | topic Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## EditFolder

- **RPC:** `bale.messaging.v2.Messaging/EditFolder`
- **Purpose:** Edit Folder through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/EditFolder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `folderId` | `int32` | Chat-folder identifier. |
| 2 | `name` | `string` | Display name. |
| 4 | `deletedPeers` | `repeated message (Cu)` | deleted Peers. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## EditTopic

- **RPC:** `bale.messaging.v2.Messaging/EditTopic`
- **Purpose:** Edit Topic through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/EditTopic` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `topicId` | `message (vzI)` | topic Id. |
| 3 | `title` | `string` | title. |
| 4 | `emoji` | `string` | emoji. |
| 5 | `state` | `int32` | state. |
| 7 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## FetchProtectedMessage

- **RPC:** `bale.messaging.v2.Messaging/FetchProtectedMessage`
- **Purpose:** Fetch Protected Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/FetchProtectedMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |
| 2 | `messageId` | `message (vzI)` | message Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ForwardMessages

- **RPC:** `bale.messaging.v2.Messaging/ForwardMessages`
- **Purpose:** Forward Messages through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ForwardMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `repeated int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `forwardedMessages` | `repeated message (PP8)` | forwarded Messages. |
| 4 | `groupedId` | `message (j1)` | grouped Id. |
| 5 | `hideSender` | `bool` | hide Sender. |
| 6 | `threadId` | `message (vzI)` | thread Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetDiscussionMessage

- **RPC:** `bale.messaging.v2.Messaging/GetDiscussionMessage`
- **Purpose:** Get Discussion Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/GetDiscussionMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `messageId` | `message (vzI)` | message Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetMessagesRepliesInfo

- **RPC:** `bale.messaging.v2.Messaging/GetMessagesRepliesInfo`
- **Purpose:** Get Messages Replies Info through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/GetMessagesRepliesInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetTopicByID

- **RPC:** `bale.messaging.v2.Messaging/GetTopicByID`
- **Purpose:** Get Topic By ID through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/GetTopicByID` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `topicId` | `message (vzI)` | topic Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## GetTopics

- **RPC:** `bale.messaging.v2.Messaging/GetTopics`
- **Purpose:** Get Topics through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/GetTopics` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `minDate` | `int64` | min Date. |
| 3 | `limit` | `int32` | Maximum number of results requested. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadDialogs

- **RPC:** `bale.messaging.v2.Messaging/LoadDialogs`
- **Purpose:** Load Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `minDate` | `int64` | min Date. |
| 2 | `limit` | `int32` | Maximum number of results requested. |
| 4 | `dialogType` | `int32` | dialog Type. |
| 5 | `excludePinnedDialogs` | `bool` | exclude Pinned Dialogs. |
| 6 | `archiveFilter` | `int32` | archive Filter. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadFolderDialogs

- **RPC:** `bale.messaging.v2.Messaging/LoadFolderDialogs`
- **Purpose:** Load Folder Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadFolderDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `minDate` | `int64` | min Date. |
| 2 | `limit` | `int32` | Maximum number of results requested. |
| 3 | `folderId` | `int32` | Chat-folder identifier. |
| 4 | `archiveFilter` | `int32` | archive Filter. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadFolders

- **RPC:** `bale.messaging.v2.Messaging/LoadFolders`
- **Purpose:** Load Folders through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadFolders` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `includeMutedUnreadPeers` | `bool` | include Muted Unread Peers. |
| 2 | `isNewUser` | `bool` | is New User. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadGroupedDialogs

- **RPC:** `bale.messaging.v2.Messaging/LoadGroupedDialogs`
- **Purpose:** Load Grouped Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadGroupedDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `archiveFilter` | `int32` | archive Filter. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadHistory

- **RPC:** `bale.messaging.v2.Messaging/LoadHistory`
- **Purpose:** Load History through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadHistory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 4 | `loadMode` | `int32` | load Mode. |
| 5 | `limit` | `int32` | Maximum number of results requested. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadPeerDialogs

- **RPC:** `bale.messaging.v2.Messaging/LoadPeerDialogs`
- **Purpose:** Load Peer Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadPeerDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (L0)` | List of target peer objects. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadPeers

- **RPC:** `bale.messaging.v2.Messaging/LoadPeers`
- **Purpose:** Load Peers through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadPeers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadPinnedMessages

- **RPC:** `bale.messaging.v2.Messaging/LoadPinnedMessages`
- **Purpose:** Load Pinned Messages through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadPinnedMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## LoadReplies

- **RPC:** `bale.messaging.v2.Messaging/LoadReplies`
- **Purpose:** Load Replies through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/LoadReplies` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `threadId` | `message (vzI)` | thread Id. |
| 3 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 4 | `loadMode` | `int32` | load Mode. |
| 5 | `limit` | `int32` | Maximum number of results requested. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MarkDialogsAsRead

- **RPC:** `bale.messaging.v2.Messaging/MarkDialogsAsRead`
- **Purpose:** Mark Dialogs As Read through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/MarkDialogsAsRead` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (Cu)` | List of target peer objects. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MarkDialogsAsUnread

- **RPC:** `bale.messaging.v2.Messaging/MarkDialogsAsUnread`
- **Purpose:** Mark Dialogs As Unread through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/MarkDialogsAsUnread` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (Cu)` | List of target peer objects. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MentionRead

- **RPC:** `bale.messaging.v2.Messaging/MentionRead`
- **Purpose:** Mention Read through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/MentionRead` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `messageId` | `message (vzI)` | message Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MessageRead

- **RPC:** `bale.messaging.v2.Messaging/MessageRead`
- **Purpose:** Message Read through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **implemented**
- **Client assessment:** Typed request now writes exPeer to field 3 as required by the extracted schema.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/MessageRead` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 3 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## MessageReceived

- **RPC:** `bale.messaging.v2.Messaging/MessageReceived`
- **Purpose:** Message Received through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/MessageReceived` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## PinDialogs

- **RPC:** `bale.messaging.v2.Messaging/PinDialogs`
- **Purpose:** Pin Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/PinDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (Cu)` | List of target peer objects. |
| 2 | `folderId` | `int32` | Chat-folder identifier. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## PinMessage

- **RPC:** `bale.messaging.v2.Messaging/PinMessage`
- **Purpose:** Pin Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/PinMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 2 | `messageId` | `message (vzI)` | message Id. |
| 3 | `justMine` | `bool` | just Mine. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## PinTopics

- **RPC:** `bale.messaging.v2.Messaging/PinTopics`
- **Purpose:** Pin Topics through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/PinTopics` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ReorderFolders

- **RPC:** `bale.messaging.v2.Messaging/ReorderFolders`
- **Purpose:** Reorder Folders through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ReorderFolders` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ReorderPinnedDialogs

- **RPC:** `bale.messaging.v2.Messaging/ReorderPinnedDialogs`
- **Purpose:** Reorder Pinned Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ReorderPinnedDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (Cu)` | List of target peer objects. |
| 2 | `folderId` | `int32` | Chat-folder identifier. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## ReorderPinnedTopics

- **RPC:** `bale.messaging.v2.Messaging/ReorderPinnedTopics`
- **Purpose:** Reorder Pinned Topics through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/ReorderPinnedTopics` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SendMessage

- **RPC:** `bale.messaging.v2.Messaging/SendMessage`
- **Purpose:** Send Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/SendMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `message` | `message (QBZ)` | Message object or message content being operated on. |
| 4 | `isOnlyForUser` | `optional wrapper (as)` | is Only For User. |
| 5 | `quotedMessageReference` | `message (PP8)` | quoted Message Reference. |
| 6 | `exPeer` | `message (AQ)` | ex Peer. |
| 7 | `isSilent` | `bool` | Suppresses recipient notifications when true. |
| 8 | `threadId` | `message (vzI)` | thread Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SendMultiMediaMessage

- **RPC:** `bale.messaging.v2.Messaging/SendMultiMediaMessage`
- **Purpose:** Send Multi Media Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/SendMultiMediaMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (AQ)` | Target user, group, channel, or bot peer object. |
| 3 | `repliedMessage` | `message (PP8)` | replied Message. |
| 4 | `groupedId` | `int64` | grouped Id. |
| 5 | `threadId` | `message (vzI)` | thread Id. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## SetTopicsView

- **RPC:** `bale.messaging.v2.Messaging/SetTopicsView`
- **Purpose:** Set Topics View through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/SetTopicsView` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |
| 2 | `topicsView` | `int32` | topics View. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UnArchiveDialogs

- **RPC:** `bale.messaging.v2.Messaging/UnArchiveDialogs`
- **Purpose:** Un Archive Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/UnArchiveDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeers` | `repeated message (Cu)` | ex Peers. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UnPinMessages

- **RPC:** `bale.messaging.v2.Messaging/UnPinMessages`
- **Purpose:** Un Pin Messages through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/UnPinMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |
| 3 | `all` | `bool` | all. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UnpinDialogs

- **RPC:** `bale.messaging.v2.Messaging/UnpinDialogs`
- **Purpose:** Unpin Dialogs through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/UnpinDialogs` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (Cu)` | List of target peer objects. |
| 2 | `folderId` | `int32` | Chat-folder identifier. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UnpinTopics

- **RPC:** `bale.messaging.v2.Messaging/UnpinTopics`
- **Purpose:** Unpin Topics through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/UnpinTopics` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `exPeer` | `message (Cu)` | ex Peer. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.

## UpdateMessage

- **RPC:** `bale.messaging.v2.Messaging/UpdateMessage`
- **Purpose:** Update Message through bale.messaging.v2.Messaging. Provides chats, message history, sending/editing/deleting messages, dialogs, pins, and folders.
- **Client status:** **implemented**
- **Client assessment:** Typed request now uses the extracted peer/rid/updatedMessage fields without the former extra field 6.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.messaging.v2.Messaging/UpdateMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (L0)` | Target user, group, channel, or bot peer object. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `updatedMessage` | `message (QBZ)` | updated Message. |

**Evidence:** `4825.47c55f7a83.js` — client protobuf descriptor and request encoder.
