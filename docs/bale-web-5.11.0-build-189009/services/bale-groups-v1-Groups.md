# bale.groups.v1.Groups

Bale Web 5.11.0 build 189009 — 54 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddDiscussionGroupAdmin

- **RPC:** `bale.groups.v1.Groups/AddDiscussionGroupAdmin`
- **Purpose:** Add Discussion Group Admin through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/AddDiscussionGroupAdmin` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channel` | `message (wX)` | channel. |
| 2 | `discussionGroup` | `message (wX)` | discussion Group. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## CreateGroup

- **RPC:** `bale.groups.v1.Groups/CreateGroup`
- **Purpose:** Create Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/CreateGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 2 | `title` | `string` | title. |
| 6 | `groupType` | `int32` | group Type. |
| 8 | `nick` | `optional wrapper (hU)` | nick. |
| 9 | `restriction` | `int32` | restriction. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## CreateGroupWelcomeMessage

- **RPC:** `bale.groups.v1.Groups/CreateGroupWelcomeMessage`
- **Purpose:** Create Group Welcome Message through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/CreateGroupWelcomeMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `int32` | group Id. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `message` | `message (QBZ)` | Message object or message content being operated on. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## DeleteGroupWelcomeMessage

- **RPC:** `bale.groups.v1.Groups/DeleteGroupWelcomeMessage`
- **Purpose:** Delete Group Welcome Message through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/DeleteGroupWelcomeMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `int32` | group Id. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## EditChannelNick

- **RPC:** `bale.groups.v1.Groups/EditChannelNick`
- **Purpose:** Edit Channel Nick through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/EditChannelNick` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `nick` | `string` | nick. |
| 3 | `randomId` | `int64` | random Id. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## EditGroupAbout

- **RPC:** `bale.groups.v1.Groups/EditGroupAbout`
- **Purpose:** Edit Group About through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/EditGroupAbout` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `about` | `optional wrapper (hU)` | about. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## EditGroupAvatar

- **RPC:** `bale.groups.v1.Groups/EditGroupAvatar`
- **Purpose:** Edit Group Avatar through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/EditGroupAvatar` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 3 | `fileLocation` | `message (KC)` | file Location. |
| 4 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## EditGroupDefaultCardNumber

- **RPC:** `bale.groups.v1.Groups/EditGroupDefaultCardNumber`
- **Purpose:** Edit Group Default Card Number through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/EditGroupDefaultCardNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `cardNumber` | `string` | card Number. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## EditGroupWelcomeMessage

- **RPC:** `bale.groups.v1.Groups/EditGroupWelcomeMessage`
- **Purpose:** Edit Group Welcome Message through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/EditGroupWelcomeMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `int32` | group Id. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 3 | `message` | `message (QBZ)` | Message object or message content being operated on. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## FetchGroupAdmins

- **RPC:** `bale.groups.v1.Groups/FetchGroupAdmins`
- **Purpose:** Fetch Group Admins through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/FetchGroupAdmins` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupOutPeer` | `message (wX)` | group Out Peer. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetBannedUsers

- **RPC:** `bale.groups.v1.Groups/GetBannedUsers`
- **Purpose:** Get Banned Users through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetBannedUsers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetCanSeeMessages

- **RPC:** `bale.groups.v1.Groups/GetCanSeeMessages`
- **Purpose:** Get Can See Messages through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetCanSeeMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `userId` | `int32` | Numeric user identifier. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetFullGroup

- **RPC:** `bale.groups.v1.Groups/GetFullGroup`
- **Purpose:** Get Full Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **implemented**
- **Client assessment:** GroupOutPeer serialization now preserves access_hash and a high-level wrapper exists.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetFullGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (wX)` | Target user, group, channel, or bot peer object. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetGroupDefaultCardNumber

- **RPC:** `bale.groups.v1.Groups/GetGroupDefaultCardNumber`
- **Purpose:** Get Group Default Card Number through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetGroupDefaultCardNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeerr` | `message (wX)` | group Peerr. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetGroupInviteURL

- **RPC:** `bale.groups.v1.Groups/GetGroupInviteURL`
- **Purpose:** Get Group Invite URL through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetGroupInviteURL` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetGroupMembersCount

- **RPC:** `bale.groups.v1.Groups/GetGroupMembersCount`
- **Purpose:** Get Group Members Count through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetGroupMembersCount` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetGroupPreview

- **RPC:** `bale.groups.v1.Groups/GetGroupPreview`
- **Purpose:** Get Group Preview through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetGroupPreview` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |
| 2 | `isOpenedOutsideBale` | `message (Ci)` | is Opened Outside Bale. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetGroupRecommendations

- **RPC:** `bale.groups.v1.Groups/GetGroupRecommendations`
- **Purpose:** Get Group Recommendations through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetGroupRecommendations` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `source` | `int32` | source. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetGroupWelcomeMessages

- **RPC:** `bale.groups.v1.Groups/GetGroupWelcomeMessages`
- **Purpose:** Get Group Welcome Messages through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetGroupWelcomeMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `int32` | group Id. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetMemberPermissions

- **RPC:** `bale.groups.v1.Groups/GetMemberPermissions`
- **Purpose:** Get Member Permissions through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetMemberPermissions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |
| 2 | `user` | `message (Uw)` | user. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetMutualGroups

- **RPC:** `bale.groups.v1.Groups/GetMutualGroups`
- **Purpose:** Get Mutual Groups through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetMutualGroups` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Uw)` | Target user, group, channel, or bot peer object. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetMyGroups

- **RPC:** `bale.groups.v1.Groups/GetMyGroups`
- **Purpose:** Get My Groups through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetMyGroups` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `mode` | `int32` | mode. |
| 2 | `isOwner` | `bool` | is Owner. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## GetPins

- **RPC:** `bale.groups.v1.Groups/GetPins`
- **Purpose:** Get Pins through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/GetPins` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `page` | `int32` | page. |
| 3 | `limit` | `int32` | Maximum number of results requested. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## InviteUser

- **RPC:** `bale.groups.v1.Groups/InviteUser`
- **Purpose:** Invite User through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/InviteUser` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 3 | `user` | `message (Uw)` | user. |
| 4 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 6 | `messageCount` | `optional wrapper (as)` | message Count. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## InviteUsers

- **RPC:** `bale.groups.v1.Groups/InviteUsers`
- **Purpose:** Invite Users through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/InviteUsers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## JoinGroup

- **RPC:** `bale.groups.v1.Groups/JoinGroup`
- **Purpose:** Join Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/JoinGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `token` | `string` | token. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## JoinPublicGroup

- **RPC:** `bale.groups.v1.Groups/JoinPublicGroup`
- **Purpose:** Join Public Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/JoinPublicGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (xM)` | Target user, group, channel, or bot peer object. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## KickUser

- **RPC:** `bale.groups.v1.Groups/KickUser`
- **Purpose:** Kick User through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/KickUser` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 3 | `user` | `message (Uw)` | user. |
| 4 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## LeaveGroup

- **RPC:** `bale.groups.v1.Groups/LeaveGroup`
- **Purpose:** Leave Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/LeaveGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 4 | `makeOrphan` | `optional wrapper (_t)` | make Orphan. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## LoadFullGroups

- **RPC:** `bale.groups.v1.Groups/LoadFullGroups`
- **Purpose:** Load Full Groups through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/LoadFullGroups` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groups` | `repeated message (wX)` | groups. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## LoadGroupAvatars

- **RPC:** `bale.groups.v1.Groups/LoadGroupAvatars`
- **Purpose:** Load Group Avatars through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/LoadGroupAvatars` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (wX)` | Target user, group, channel, or bot peer object. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## LoadGroups

- **RPC:** `bale.groups.v1.Groups/LoadGroups`
- **Purpose:** Load Groups through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **implemented**
- **Client assessment:** High-level client now uses repeated GroupOutPeer objects in field 1.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/LoadGroups` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (wX)` | List of target peer objects. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## LoadMembers

- **RPC:** `bale.groups.v1.Groups/LoadMembers`
- **Purpose:** Load Members through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/LoadMembers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |
| 2 | `limit` | `int32` | Maximum number of results requested. |
| 3 | `next` | `optional wrapper (vt)` | next. |
| 4 | `condition` | `message (bx)` | condition. |
| 5 | `fillPresence` | `optional wrapper (_t)` | fill Presence. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## MakeUserAdmin

- **RPC:** `bale.groups.v1.Groups/MakeUserAdmin`
- **Purpose:** Make User Admin through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/MakeUserAdmin` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `userPeer` | `message (Uw)` | user Peer. |
| 3 | `adminTitle` | `optional wrapper (hU)` | admin Title. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## PinMessage

- **RPC:** `bale.groups.v1.Groups/PinMessage`
- **Purpose:** Pin Message through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/PinMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `senderUserId` | `int32` | sender User Id. |
| 2 | `groupPeer` | `message (wX)` | group Peer. |
| 3 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 4 | `msgRid` | `int64` | msg Rid. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## RemoveDiscussionGroup

- **RPC:** `bale.groups.v1.Groups/RemoveDiscussionGroup`
- **Purpose:** Remove Discussion Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/RemoveDiscussionGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 2 | `channel` | `message (wX)` | channel. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## RemoveGroupAvatar

- **RPC:** `bale.groups.v1.Groups/RemoveGroupAvatar`
- **Purpose:** Remove Group Avatar through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/RemoveGroupAvatar` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 4 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 6 | `avaterId` | `message (j1)` | avater Id. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## RemovePin

- **RPC:** `bale.groups.v1.Groups/RemovePin`
- **Purpose:** Remove Pin through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/RemovePin` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## RemoveSinglePin

- **RPC:** `bale.groups.v1.Groups/RemoveSinglePin`
- **Purpose:** Remove Single Pin through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/RemoveSinglePin` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `msgRid` | `int64` | msg Rid. |
| 3 | `msgDate` | `int64` | msg Date. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## RemoveUserAdmin

- **RPC:** `bale.groups.v1.Groups/RemoveUserAdmin`
- **Purpose:** Remove User Admin through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/RemoveUserAdmin` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `userPeer` | `message (Uw)` | user Peer. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## RevokeInviteURL

- **RPC:** `bale.groups.v1.Groups/RevokeInviteURL`
- **Purpose:** Revoke Invite URL through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/RevokeInviteURL` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetAvailableReactions

- **RPC:** `bale.groups.v1.Groups/SetAvailableReactions`
- **Purpose:** Set Available Reactions through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetAvailableReactions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |
| 2 | `codes` | `repeated string` | codes. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetCanSeeHistory

- **RPC:** `bale.groups.v1.Groups/SetCanSeeHistory`
- **Purpose:** Set Can See History through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetCanSeeHistory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `canSeeHistory` | `bool` | can See History. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetCanSeeMessages

- **RPC:** `bale.groups.v1.Groups/SetCanSeeMessages`
- **Purpose:** Set Can See Messages through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetCanSeeMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `userId` | `int32` | Numeric user identifier. |
| 3 | `canSeeMessages` | `bool` | can See Messages. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetDiscussionGroup

- **RPC:** `bale.groups.v1.Groups/SetDiscussionGroup`
- **Purpose:** Set Discussion Group through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetDiscussionGroup` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `rid` | `int64` | Client-generated random request/message identifier used for idempotency and correlation. |
| 2 | `channel` | `message (wX)` | channel. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetGroupDefaultPermissions

- **RPC:** `bale.groups.v1.Groups/SetGroupDefaultPermissions`
- **Purpose:** Set Group Default Permissions through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetGroupDefaultPermissions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |
| 2 | `permissions` | `message (xB)` | permissions. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetMemberCustomTitle

- **RPC:** `bale.groups.v1.Groups/SetMemberCustomTitle`
- **Purpose:** Set Member Custom Title through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetMemberCustomTitle` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `int32` | group Id. |
| 2 | `memberId` | `int32` | member Id. |
| 3 | `title` | `string` | title. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetMemberPermissions

- **RPC:** `bale.groups.v1.Groups/SetMemberPermissions`
- **Purpose:** Set Member Permissions through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetMemberPermissions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |
| 2 | `user` | `message (Uw)` | user. |
| 3 | `permissions` | `message (xB)` | permissions. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetMessageCategories

- **RPC:** `bale.groups.v1.Groups/SetMessageCategories`
- **Purpose:** Set Message Categories through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetMessageCategories` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `int32` | channel Id. |
| 2 | `isEnabled` | `bool` | is Enabled. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetRestriction

- **RPC:** `bale.groups.v1.Groups/SetRestriction`
- **Purpose:** Set Restriction through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetRestriction` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupOutPeer` | `message (wX)` | group Out Peer. |
| 2 | `restriction` | `int32` | restriction. |
| 3 | `nick` | `optional wrapper (hU)` | nick. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetSignMessages

- **RPC:** `bale.groups.v1.Groups/SetSignMessages`
- **Purpose:** Set Sign Messages through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetSignMessages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `signMessages` | `bool` | sign Messages. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetSlowMode

- **RPC:** `bale.groups.v1.Groups/SetSlowMode`
- **Purpose:** Set Slow Mode through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetSlowMode` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `group` | `message (wX)` | group. |
| 2 | `seconds` | `optional wrapper (as)` | seconds. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## SetTopics

- **RPC:** `bale.groups.v1.Groups/SetTopics`
- **Purpose:** Set Topics through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/SetTopics` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `int32` | group Id. |
| 2 | `topicsEnabled` | `bool` | topics Enabled. |
| 3 | `topicsView` | `int32` | topics View. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.

## TransferOwnership

- **RPC:** `bale.groups.v1.Groups/TransferOwnership`
- **Purpose:** Transfer Ownership through bale.groups.v1.Groups. Manages group/channel membership, metadata, permissions, invitations, and administration.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.groups.v1.Groups/TransferOwnership` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupPeer` | `message (wX)` | group Peer. |
| 2 | `newOwner` | `int32` | new Owner. |

**Evidence:** `1730.8d0087a61d.js` — client protobuf descriptor and request encoder.
