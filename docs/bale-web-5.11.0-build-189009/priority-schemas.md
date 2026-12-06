# Priority RPC schemas: chats, media, groups, channels, and contacts

Source: Bale Web 5.11.0 build 189009. These are reverse-engineered private protobuf schemas, not the public Bot API.

> **Limitation:** This is a partial research index. Aliases reused across webpack modules were not always resolved correctly; see `tested-schema-audit.md`. Dedicated live-confirmed schemas take precedence.

Aliases are minified client identifiers. `repeated=true` means a repeated field; `wrapper=true` means an optional protobuf wrapper. Nested aliases can be resolved in `priority-schemas.json`. Live-confirmed UI flows are listed separately when available.

## ai.bale.server.Files

Bundle: `index.js`; RPC count: 8.

### GetNasimFileUploadUrl

- RPC: `ai.bale.server.Files/GetNasimFileUploadUrl`
- Request alias: `_`; response alias: `E`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `expectedSize` | `int32` | false | false |
| 2 | `crc` | `int64` | false | false |
| 3 | `uid` | `int64` | false | false |
| 4 | `name` | `string` | false | false |
| 5 | `mimeType` | `string` | false | false |
| 6 | `exPeer` | `h.Cu` | false | false |
| 7 | `sendType` | `d.Eb` | false | false |
| 8 | `chunkSize` | `int64` | false | false |
| 9 | `compressedSize` | `int32` | false | false |
| 10 | `fileKind` | `int32` | false | false |
| 11 | `temporaryLifetimeDays` | `int32` | false | false |

### GetNasimFileUrls

- RPC: `ai.bale.server.Files/GetNasimFileUrls`
- Request alias: `w`; response alias: `T`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `files` | `d.KC` | true | false |
| 2 | `ciphertext` | `bool` | false | false |

### GetNasimFileUrl

- RPC: `ai.bale.server.Files/GetNasimFileUrl`
- Request alias: `I`; response alias: `P`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `file` | `d.KC` | false | false |
| 2 | `ciphertext` | `bool` | false | false |

### GetNasimFileUploadResume

- RPC: `ai.bale.server.Files/GetNasimFileUploadResume`
- Request alias: `O`; response alias: `U`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `file` | `d.KC` | false | false |

### FileUploadCancel

- RPC: `ai.bale.server.Files/FileUploadCancel`
- Request alias: `M`; response alias: `F`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `file` | `d.KC` | false | false |

### GetNasimFilePublicUrl

- RPC: `ai.bale.server.Files/GetNasimFilePublicUrl`
- Request alias: `V`; response alias: `B`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `h.xM` | false | false |
| 2 | `file` | `d.KC` | false | false |
| 3 | `filename` | `f.hU` | false | true |

### GetUploadLimits

- RPC: `ai.bale.server.Files/GetUploadLimits`
- Request alias: `z`; response alias: `q`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### GetFileHashes

- RPC: `ai.bale.server.Files/GetFileHashes`
- Request alias: `H`; response alias: `Y`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `file` | `d.KC` | false | false |
| 2 | `offset` | `int64` | false | false |

## bale.abacus.v1.Abacus

Bundle: `messaging.js`; RPC count: 9.

### LoadReactions

- RPC: `bale.abacus.v1.Abacus/LoadReactions`
- Request alias: `h`; response alias: `k`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.L0` | false | false |
| 3 | `ignoreCountViews` | `bool` | false | false |

### MessageSetReaction

- RPC: `bale.abacus.v1.Abacus/MessageSetReaction`
- Request alias: `c`; response alias: `v`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.L0` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `code` | `string` | false | false |
| 4 | `date` | `int64` | false | false |
| 5 | `source` | `int32` | false | false |

### MessageRemoveReaction

- RPC: `bale.abacus.v1.Abacus/MessageRemoveReaction`
- Request alias: `p`; response alias: `v`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.L0` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `code` | `string` | false | false |
| 4 | `date` | `int64` | false | false |
| 5 | `source` | `int32` | false | false |

### GetMessagesReactions

- RPC: `bale.abacus.v1.Abacus/GetMessagesReactions`
- Request alias: `g`; response alias: `b`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.L0` | false | false |
| 3 | `originPeer` | `s.L0` | false | false |
| 5 | `source` | `int32` | false | false |

### GetMessageReactionsList

- RPC: `bale.abacus.v1.Abacus/GetMessageReactionsList`
- Request alias: `u`; response alias: `f`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.L0` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `date` | `int64` | false | false |
| 4 | `code` | `string` | false | false |
| 5 | `page` | `int32` | false | false |
| 6 | `limit` | `int32` | false | false |

### GetMessagesViews

- RPC: `bale.abacus.v1.Abacus/GetMessagesViews`
- Request alias: `m`; response alias: `y`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.L0` | false | false |
| 3 | `increment` | `bool` | false | false |
| 5 | `source` | `int32` | false | false |

### EnableShowReactionFlag

- RPC: `bale.abacus.v1.Abacus/EnableShowReactionFlag`
- Request alias: `w`; response alias: `r.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### GetShowReactionFlag

- RPC: `bale.abacus.v1.Abacus/GetShowReactionFlag`
- Request alias: `I`; response alias: `j`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### MessageReactionsRead

- RPC: `bale.abacus.v1.Abacus/MessageReactionsRead`
- Request alias: `C`; response alias: `r.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `s.Cu` | false | false |
| 2 | `messageId` | `o.vzI` | false | false |

## bale.groups.v1.Groups

Bundle: `groups.js`; RPC count: 54.

### LoadFullGroups

- RPC: `bale.groups.v1.Groups/LoadFullGroups`
- Request alias: `h`; response alias: `k`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groups` | `c.wX` | true | false |

### GetFullGroup

- RPC: `bale.groups.v1.Groups/GetFullGroup`
- Request alias: `ek`; response alias: `eb`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.wX` | false | false |

### LoadMembers

- RPC: `bale.groups.v1.Groups/LoadMembers`
- Request alias: `b`; response alias: `g`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |
| 2 | `limit` | `int32` | false | false |
| 3 | `next` | `s.vt` | false | true |
| 4 | `condition` | `u.bx` | false | false |
| 5 | `fillPresence` | `s._t` | false | true |

### GetMyGroups

- RPC: `bale.groups.v1.Groups/GetMyGroups`
- Request alias: `v`; response alias: `w`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `mode` | `int32` | false | false |
| 2 | `isOwner` | `bool` | false | false |

### LoadGroupAvatars

- RPC: `bale.groups.v1.Groups/LoadGroupAvatars`
- Request alias: `m`; response alias: `I`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.wX` | false | false |

### CreateGroup

- RPC: `bale.groups.v1.Groups/CreateGroup`
- Request alias: `y`; response alias: `V`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `rid` | `int64` | false | false |
| 2 | `title` | `string` | false | false |
| 6 | `groupType` | `int32` | false | false |
| 8 | `nick` | `s.hU` | false | true |
| 9 | `restriction` | `int32` | false | false |

### InviteUsers

- RPC: `bale.groups.v1.Groups/InviteUsers`
- Request alias: `O`; response alias: `M`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `rid` | `int64` | false | false |

### EditGroupDefaultCardNumber

- RPC: `bale.groups.v1.Groups/EditGroupDefaultCardNumber`
- Request alias: `j`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `cardNumber` | `string` | false | false |

### GetGroupDefaultCardNumber

- RPC: `bale.groups.v1.Groups/GetGroupDefaultCardNumber`
- Request alias: `P`; response alias: `G`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeerr` | `c.wX` | false | false |

### EditGroupAvatar

- RPC: `bale.groups.v1.Groups/EditGroupAvatar`
- Request alias: `z`; response alias: `T`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 3 | `fileLocation` | `o.KC` | false | false |
| 4 | `rid` | `int64` | false | false |

### RemoveGroupAvatar

- RPC: `bale.groups.v1.Groups/RemoveGroupAvatar`
- Request alias: `q`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 4 | `rid` | `int64` | false | false |
| 6 | `avaterId` | `r.j1` | false | false |

### EditGroupAbout

- RPC: `bale.groups.v1.Groups/EditGroupAbout`
- Request alias: `B`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `about` | `s.hU` | false | true |

### EditChannelNick

- RPC: `bale.groups.v1.Groups/EditChannelNick`
- Request alias: `U`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `nick` | `string` | false | false |
| 3 | `randomId` | `int64` | false | false |

### InviteUser

- RPC: `bale.groups.v1.Groups/InviteUser`
- Request alias: `X`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 3 | `user` | `c.Uw` | false | false |
| 4 | `rid` | `int64` | false | false |
| 6 | `messageCount` | `s.as` | false | true |

### LeaveGroup

- RPC: `bale.groups.v1.Groups/LeaveGroup`
- Request alias: `N`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `rid` | `int64` | false | false |
| 4 | `makeOrphan` | `s._t` | false | true |

### KickUser

- RPC: `bale.groups.v1.Groups/KickUser`
- Request alias: `C`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 3 | `user` | `c.Uw` | false | false |
| 4 | `rid` | `int64` | false | false |

### MakeUserAdmin

- RPC: `bale.groups.v1.Groups/MakeUserAdmin`
- Request alias: `A`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `userPeer` | `c.Uw` | false | false |
| 3 | `adminTitle` | `s.hU` | false | true |

### RemoveUserAdmin

- RPC: `bale.groups.v1.Groups/RemoveUserAdmin`
- Request alias: `R`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `userPeer` | `c.Uw` | false | false |

### TransferOwnership

- RPC: `bale.groups.v1.Groups/TransferOwnership`
- Request alias: `E`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `newOwner` | `int32` | false | false |

### GetGroupInviteURL

- RPC: `bale.groups.v1.Groups/GetGroupInviteURL`
- Request alias: `L`; response alias: `D`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |

### RevokeInviteURL

- RPC: `bale.groups.v1.Groups/RevokeInviteURL`
- Request alias: `x`; response alias: `D`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |

### JoinGroup

- RPC: `bale.groups.v1.Groups/JoinGroup`
- Request alias: `J`; response alias: `W`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `token` | `string` | false | false |

### JoinPublicGroup

- RPC: `bale.groups.v1.Groups/JoinPublicGroup`
- Request alias: `K`; response alias: `Q`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.xM` | false | false |

### PinMessage

- RPC: `bale.groups.v1.Groups/PinMessage`
- Request alias: `F`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `senderUserId` | `int32` | false | false |
| 2 | `groupPeer` | `c.wX` | false | false |
| 3 | `date` | `int64` | false | false |
| 4 | `msgRid` | `int64` | false | false |

### RemovePin

- RPC: `bale.groups.v1.Groups/RemovePin`
- Request alias: `Y`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |

### RemoveSinglePin

- RPC: `bale.groups.v1.Groups/RemoveSinglePin`
- Request alias: `H`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `msgRid` | `int64` | false | false |
| 3 | `msgDate` | `int64` | false | false |

### GetPins

- RPC: `bale.groups.v1.Groups/GetPins`
- Request alias: `eu`; response alias: `ed`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `page` | `int32` | false | false |
| 3 | `limit` | `int32` | false | false |

### SetCanSeeMessages

- RPC: `bale.groups.v1.Groups/SetCanSeeMessages`
- Request alias: `_`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `userId` | `int32` | false | false |
| 3 | `canSeeMessages` | `bool` | false | false |

### GetCanSeeMessages

- RPC: `bale.groups.v1.Groups/GetCanSeeMessages`
- Request alias: `ei`; response alias: `Z`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `userId` | `int32` | false | false |

### GetMemberPermissions

- RPC: `bale.groups.v1.Groups/GetMemberPermissions`
- Request alias: `ea`; response alias: `ec`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |
| 2 | `user` | `c.Uw` | false | false |

### SetMemberPermissions

- RPC: `bale.groups.v1.Groups/SetMemberPermissions`
- Request alias: `ep`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |
| 2 | `user` | `c.Uw` | false | false |
| 3 | `permissions` | `u.xB` | false | false |

### SetGroupDefaultPermissions

- RPC: `bale.groups.v1.Groups/SetGroupDefaultPermissions`
- Request alias: `ef`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |
| 2 | `permissions` | `u.xB` | false | false |

### SetRestriction

- RPC: `bale.groups.v1.Groups/SetRestriction`
- Request alias: `en`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupOutPeer` | `c.wX` | false | false |
| 2 | `restriction` | `int32` | false | false |
| 3 | `nick` | `s.hU` | false | true |

### FetchGroupAdmins

- RPC: `bale.groups.v1.Groups/FetchGroupAdmins`
- Request alias: `et`; response alias: `er`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupOutPeer` | `c.wX` | false | false |

### LoadGroups

- RPC: `bale.groups.v1.Groups/LoadGroups`
- Request alias: `eo`; response alias: `es`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.wX` | true | false |

### GetGroupMembersCount

- RPC: `bale.groups.v1.Groups/GetGroupMembersCount`
- Request alias: `el`; response alias: `eh`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |

### SetAvailableReactions

- RPC: `bale.groups.v1.Groups/SetAvailableReactions`
- Request alias: `eg`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |
| 2 | `codes` | `string` | true | false |

### GetMutualGroups

- RPC: `bale.groups.v1.Groups/GetMutualGroups`
- Request alias: `ev`; response alias: `ew`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Uw` | false | false |

### SetDiscussionGroup

- RPC: `bale.groups.v1.Groups/SetDiscussionGroup`
- Request alias: `em`; response alias: `eI`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `rid` | `int64` | false | false |
| 2 | `channel` | `c.wX` | false | false |

### RemoveDiscussionGroup

- RPC: `bale.groups.v1.Groups/RemoveDiscussionGroup`
- Request alias: `ey`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `rid` | `int64` | false | false |
| 2 | `channel` | `c.wX` | false | false |

### AddDiscussionGroupAdmin

- RPC: `bale.groups.v1.Groups/AddDiscussionGroupAdmin`
- Request alias: `eS`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `channel` | `c.wX` | false | false |
| 2 | `discussionGroup` | `c.wX` | false | false |

### GetBannedUsers

- RPC: `bale.groups.v1.Groups/GetBannedUsers`
- Request alias: `ej`; response alias: `eP`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |

### SetCanSeeHistory

- RPC: `bale.groups.v1.Groups/SetCanSeeHistory`
- Request alias: `eG`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `canSeeHistory` | `bool` | false | false |

### SetSignMessages

- RPC: `bale.groups.v1.Groups/SetSignMessages`
- Request alias: `eV`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupPeer` | `c.wX` | false | false |
| 2 | `signMessages` | `bool` | false | false |

### GetGroupPreview

- RPC: `bale.groups.v1.Groups/GetGroupPreview`
- Request alias: `ez`; response alias: `eT`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `token` | `string` | false | false |
| 2 | `isOpenedOutsideBale` | `r.Ci` | false | false |

### GetGroupRecommendations

- RPC: `bale.groups.v1.Groups/GetGroupRecommendations`
- Request alias: `eB`; response alias: `eq`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `source` | `int32` | false | false |

### SetMemberCustomTitle

- RPC: `bale.groups.v1.Groups/SetMemberCustomTitle`
- Request alias: `eU`; response alias: `eO`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupId` | `int32` | false | false |
| 2 | `memberId` | `int32` | false | false |
| 3 | `title` | `string` | false | false |

### SetSlowMode

- RPC: `bale.groups.v1.Groups/SetSlowMode`
- Request alias: `eM`; response alias: `eX`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `group` | `c.wX` | false | false |
| 2 | `seconds` | `s.as` | false | true |

### SetMessageCategories

- RPC: `bale.groups.v1.Groups/SetMessageCategories`
- Request alias: `eN`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `channelId` | `int32` | false | false |
| 2 | `isEnabled` | `bool` | false | false |

### GetGroupWelcomeMessages

- RPC: `bale.groups.v1.Groups/GetGroupWelcomeMessages`
- Request alias: `eC`; response alias: `eA`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupId` | `int32` | false | false |

### CreateGroupWelcomeMessage

- RPC: `bale.groups.v1.Groups/CreateGroupWelcomeMessage`
- Request alias: `eR`; response alias: `eE`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupId` | `int32` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `message` | `d.QBZ` | false | false |

### EditGroupWelcomeMessage

- RPC: `bale.groups.v1.Groups/EditGroupWelcomeMessage`
- Request alias: `eD`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupId` | `int32` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `message` | `d.QBZ` | false | false |

### DeleteGroupWelcomeMessage

- RPC: `bale.groups.v1.Groups/DeleteGroupWelcomeMessage`
- Request alias: `eL`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupId` | `int32` | false | false |
| 2 | `rid` | `int64` | false | false |

### SetTopics

- RPC: `bale.groups.v1.Groups/SetTopics`
- Request alias: `ex`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groupId` | `int32` | false | false |
| 2 | `topicsEnabled` | `bool` | false | false |
| 3 | `topicsView` | `int32` | false | false |

## bale.messaging.v2.Messaging

Bundle: `messaging.js`; RPC count: 46.

### SendMessage

- RPC: `bale.messaging.v2.Messaging/SendMessage`
- Request alias: `h`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `message` | `d.QBZ` | false | false |
| 4 | `isOnlyForUser` | `r.as` | false | true |
| 5 | `quotedMessageReference` | `d.PP8` | false | false |
| 6 | `exPeer` | `c.AQ` | false | false |
| 7 | `isSilent` | `bool` | false | false |
| 8 | `threadId` | `d.vzI` | false | false |

### ForwardMessages

- RPC: `bale.messaging.v2.Messaging/ForwardMessages`
- Request alias: `g`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.AQ` | false | false |
| 2 | `rid` | `int64` | true | false |
| 3 | `forwardedMessages` | `d.PP8` | true | false |
| 4 | `groupedId` | `o.j1` | false | false |
| 5 | `hideSender` | `bool` | false | false |
| 6 | `threadId` | `d.vzI` | false | false |

### SendMultiMediaMessage

- RPC: `bale.messaging.v2.Messaging/SendMultiMediaMessage`
- Request alias: `k`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.AQ` | false | false |
| 3 | `repliedMessage` | `d.PP8` | false | false |
| 4 | `groupedId` | `int64` | false | false |
| 5 | `threadId` | `d.vzI` | false | false |

### UpdateMessage

- RPC: `bale.messaging.v2.Messaging/UpdateMessage`
- Request alias: `b`; response alias: `a.pQ`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |
| 2 | `rid` | `int64` | false | false |
| 3 | `updatedMessage` | `d.QBZ` | false | false |

### MessageReceived

- RPC: `bale.messaging.v2.Messaging/MessageReceived`
- Request alias: `m`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |
| 2 | `date` | `int64` | false | false |

### MessageRead

- RPC: `bale.messaging.v2.Messaging/MessageRead`
- Request alias: `y`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |
| 2 | `date` | `int64` | false | false |
| 3 | `exPeer` | `c.Cu` | false | false |

### DeleteMessage

- RPC: `bale.messaging.v2.Messaging/DeleteMessage`
- Request alias: `w`; response alias: `a.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |
| 2 | `rids` | `int64` | true | false |
| 3 | `dates` | `d.LWL` | false | false |
| 4 | `justMine` | `r._t` | false | true |

### ClearChat

- RPC: `bale.messaging.v2.Messaging/ClearChat`
- Request alias: `I`; response alias: `a.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |

### DeleteChat

- RPC: `bale.messaging.v2.Messaging/DeleteChat`
- Request alias: `j`; response alias: `a.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |

### LoadHistory

- RPC: `bale.messaging.v2.Messaging/LoadHistory`
- Request alias: `P`; response alias: `T`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.L0` | false | false |
| 2 | `date` | `int64` | false | false |
| 4 | `loadMode` | `int32` | false | false |
| 5 | `limit` | `int32` | false | false |

### LoadDialogs

- RPC: `bale.messaging.v2.Messaging/LoadDialogs`
- Request alias: `O`; response alias: `M`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `minDate` | `int64` | false | false |
| 2 | `limit` | `int32` | false | false |
| 4 | `dialogType` | `int32` | false | false |
| 5 | `excludePinnedDialogs` | `bool` | false | false |
| 6 | `archiveFilter` | `int32` | false | false |

### LoadGroupedDialogs

- RPC: `bale.messaging.v2.Messaging/LoadGroupedDialogs`
- Request alias: `R`; response alias: `q`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 2 | `archiveFilter` | `int32` | false | false |

### LoadPeerDialogs

- RPC: `bale.messaging.v2.Messaging/LoadPeerDialogs`
- Request alias: `U`; response alias: `B`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.L0` | true | false |

### CreateThread

- RPC: `bale.messaging.v2.Messaging/CreateThread`
- Request alias: `p`; response alias: `v`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.AQ` | false | false |
| 2 | `date` | `int64` | false | false |
| 3 | `randomId` | `int64` | false | false |
| 4 | `title` | `string` | false | false |

### GetDiscussionMessage

- RPC: `bale.messaging.v2.Messaging/GetDiscussionMessage`
- Request alias: `z`; response alias: `D`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |
| 2 | `messageId` | `d.vzI` | false | false |

### LoadReplies

- RPC: `bale.messaging.v2.Messaging/LoadReplies`
- Request alias: `N`; response alias: `E`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |
| 2 | `threadId` | `d.vzI` | false | false |
| 3 | `date` | `int64` | false | false |
| 4 | `loadMode` | `int32` | false | false |
| 5 | `limit` | `int32` | false | false |

### GetMessagesRepliesInfo

- RPC: `bale.messaging.v2.Messaging/GetMessagesRepliesInfo`
- Request alias: `A`; response alias: `x`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |

### PinDialogs

- RPC: `bale.messaging.v2.Messaging/PinDialogs`
- Request alias: `G`; response alias: `L`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.Cu` | true | false |
| 2 | `folderId` | `int32` | false | false |

### UnpinDialogs

- RPC: `bale.messaging.v2.Messaging/UnpinDialogs`
- Request alias: `_`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.Cu` | true | false |
| 2 | `folderId` | `int32` | false | false |

### ReorderPinnedDialogs

- RPC: `bale.messaging.v2.Messaging/ReorderPinnedDialogs`
- Request alias: `Z`; response alias: `X`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.Cu` | true | false |
| 2 | `folderId` | `int32` | false | false |

### MentionRead

- RPC: `bale.messaging.v2.Messaging/MentionRead`
- Request alias: `F`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |
| 2 | `messageId` | `d.vzI` | false | false |

### CreateReservedFolder

- RPC: `bale.messaging.v2.Messaging/CreateReservedFolder`
- Request alias: `en`; response alias: `ei`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `folderId` | `int32` | false | false |

### LoadFolders

- RPC: `bale.messaging.v2.Messaging/LoadFolders`
- Request alias: `et`; response alias: `eo`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `includeMutedUnreadPeers` | `bool` | false | false |
| 2 | `isNewUser` | `bool` | false | false |

### ReorderFolders

- RPC: `bale.messaging.v2.Messaging/ReorderFolders`
- Request alias: `er`; response alias: `es`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### DeleteFolder

- RPC: `bale.messaging.v2.Messaging/DeleteFolder`
- Request alias: `ed`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `folderId` | `int32` | false | false |

### EditFolder

- RPC: `bale.messaging.v2.Messaging/EditFolder`
- Request alias: `ea`; response alias: `ec`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `folderId` | `int32` | false | false |
| 2 | `name` | `string` | false | false |
| 4 | `deletedPeers` | `c.Cu` | true | false |

### LoadFolderDialogs

- RPC: `bale.messaging.v2.Messaging/LoadFolderDialogs`
- Request alias: `eu`; response alias: `el`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `minDate` | `int64` | false | false |
| 2 | `limit` | `int32` | false | false |
| 3 | `folderId` | `int32` | false | false |
| 4 | `archiveFilter` | `int32` | false | false |

### FetchProtectedMessage

- RPC: `bale.messaging.v2.Messaging/FetchProtectedMessage`
- Request alias: `ef`; response alias: `ep`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.AQ` | false | false |
| 2 | `messageId` | `d.vzI` | false | false |

### MarkDialogsAsUnread

- RPC: `bale.messaging.v2.Messaging/MarkDialogsAsUnread`
- Request alias: `ev`; response alias: `a.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.Cu` | true | false |

### MarkDialogsAsRead

- RPC: `bale.messaging.v2.Messaging/MarkDialogsAsRead`
- Request alias: `eh`; response alias: `a.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `c.Cu` | true | false |

### PinMessage

- RPC: `bale.messaging.v2.Messaging/PinMessage`
- Request alias: `Q`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |
| 2 | `messageId` | `d.vzI` | false | false |
| 3 | `justMine` | `bool` | false | false |

### UnPinMessages

- RPC: `bale.messaging.v2.Messaging/UnPinMessages`
- Request alias: `H`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |
| 3 | `all` | `bool` | false | false |

### LoadPinnedMessages

- RPC: `bale.messaging.v2.Messaging/LoadPinnedMessages`
- Request alias: `J`; response alias: `Y`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `c.Cu` | false | false |

### LoadPeers

- RPC: `bale.messaging.v2.Messaging/LoadPeers`
- Request alias: `ek`; response alias: `eg`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### ArchiveDialogs

- RPC: `bale.messaging.v2.Messaging/ArchiveDialogs`
- Request alias: `C`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeers` | `c.Cu` | true | false |

### UnArchiveDialogs

- RPC: `bale.messaging.v2.Messaging/UnArchiveDialogs`
- Request alias: `S`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeers` | `c.Cu` | true | false |

### CreateTopic

- RPC: `bale.messaging.v2.Messaging/CreateTopic`
- Request alias: `eb`; response alias: `em`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `title` | `string` | false | false |
| 3 | `rid` | `int64` | false | false |
| 4 | `emoji` | `string` | false | false |

### EditTopic

- RPC: `bale.messaging.v2.Messaging/EditTopic`
- Request alias: `ey`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `topicId` | `d.vzI` | false | false |
| 3 | `title` | `string` | false | false |
| 4 | `emoji` | `string` | false | false |
| 5 | `state` | `int32` | false | false |
| 7 | `rid` | `int64` | false | false |

### GetTopics

- RPC: `bale.messaging.v2.Messaging/GetTopics`
- Request alias: `ew`; response alias: `eI`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `minDate` | `int64` | false | false |
| 3 | `limit` | `int32` | false | false |

### GetTopicByID

- RPC: `bale.messaging.v2.Messaging/GetTopicByID`
- Request alias: `ej`; response alias: `eC`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `topicId` | `d.vzI` | false | false |

### DeleteTopic

- RPC: `bale.messaging.v2.Messaging/DeleteTopic`
- Request alias: `eS`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `topicId` | `d.vzI` | false | false |

### SetTopicsView

- RPC: `bale.messaging.v2.Messaging/SetTopicsView`
- Request alias: `eP`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `topicsView` | `int32` | false | false |

### ClearTopic

- RPC: `bale.messaging.v2.Messaging/ClearTopic`
- Request alias: `eV`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |
| 2 | `topicId` | `d.vzI` | false | false |

### PinTopics

- RPC: `bale.messaging.v2.Messaging/PinTopics`
- Request alias: `eT`; response alias: `eO`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |

### UnpinTopics

- RPC: `bale.messaging.v2.Messaging/UnpinTopics`
- Request alias: `eM`; response alias: `a.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |

### ReorderPinnedTopics

- RPC: `bale.messaging.v2.Messaging/ReorderPinnedTopics`
- Request alias: `eR`; response alias: `eq`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `exPeer` | `c.Cu` | false | false |

## bale.presence.v1.Presence

Bundle: `messaging.js`; RPC count: 11.

### Typing

- RPC: `bale.presence.v1.Presence/Typing`
- Request alias: `l`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `d.L0` | false | false |
| 3 | `typingType` | `int32` | false | false |

### StopTyping

- RPC: `bale.presence.v1.Presence/StopTyping`
- Request alias: `f`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `d.L0` | false | false |
| 2 | `typingType` | `int32` | false | false |

### SetOnline

- RPC: `bale.presence.v1.Presence/SetOnline`
- Request alias: `p`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `isOnline` | `bool` | false | false |
| 2 | `timeout` | `int64` | false | false |
| 3 | `deviceType` | `int32` | false | false |
| 4 | `deviceCategory` | `r.hU` | false | true |

### SubscribeToOnline

- RPC: `bale.presence.v1.Presence/SubscribeToOnline`
- Request alias: `v`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `users` | `d.Uw` | true | false |

### SubscribeFromOnline

- RPC: `bale.presence.v1.Presence/SubscribeFromOnline`
- Request alias: `h`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `users` | `d.Uw` | true | false |

### SubscribeToGroupOnline

- RPC: `bale.presence.v1.Presence/SubscribeToGroupOnline`
- Request alias: `k`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groups` | `d.wX` | true | false |

### SubscribeFromGroupOnline

- RPC: `bale.presence.v1.Presence/SubscribeFromGroupOnline`
- Request alias: `g`; response alias: `s.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `groups` | `d.wX` | true | false |

### GetGroupOnlineCount

- RPC: `bale.presence.v1.Presence/GetGroupOnlineCount`
- Request alias: `b`; response alias: `y`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `d.wX` | false | false |

### GetContactsPresences

- RPC: `bale.presence.v1.Presence/GetContactsPresences`
- Request alias: `w`; response alias: `I`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `limit` | `r.as` | false | true |

### GetGroupMembersPresences

- RPC: `bale.presence.v1.Presence/GetGroupMembersPresences`
- Request alias: `m`; response alias: `j`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `d.wX` | false | false |

### GetUsersPresence

- RPC: `bale.presence.v1.Presence/GetUsersPresence`
- Request alias: `C`; response alias: `S`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 2 | `doSubscribe` | `r._t` | false | true |

## bale.users.v1.Users

Bundle: `index.js`; RPC count: 36.

### EditName

- RPC: `bale.users.v1.Users/EditName`
- Request alias: `eI`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `name` | `string` | false | false |

### EditNickName

- RPC: `bale.users.v1.Users/EditNickName`
- Request alias: `eP`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `nickname` | `h.hU` | false | true |

### CheckNickName

- RPC: `bale.users.v1.Users/CheckNickName`
- Request alias: `eO`; response alias: `g.Em`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `nickname` | `string` | false | false |

### EditAbout

- RPC: `bale.users.v1.Users/EditAbout`
- Request alias: `eM`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `about` | `h.hU` | false | true |

### EditSex

- RPC: `bale.users.v1.Users/EditSex`
- Request alias: `eU`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `sex` | `int32` | false | false |

### EditBirthDate

- RPC: `bale.users.v1.Users/EditBirthDate`
- Request alias: `eF`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `date` | `int64` | false | false |

### EditAvatar

- RPC: `bale.users.v1.Users/EditAvatar`
- Request alias: `eV`; response alias: `eB`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `fileLocation` | `f.KC` | false | false |

### RemoveAvatar

- RPC: `bale.users.v1.Users/RemoveAvatar`
- Request alias: `eH`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `avaterId` | `d.j1` | false | false |

### EditMyTimeZone

- RPC: `bale.users.v1.Users/EditMyTimeZone`
- Request alias: `eY`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `tz` | `string` | false | false |

### EditMyPreferredLanguages

- RPC: `bale.users.v1.Users/EditMyPreferredLanguages`
- Request alias: `ez`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### EditUserLocalName

- RPC: `bale.users.v1.Users/EditUserLocalName`
- Request alias: `w`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `uid` | `int32` | false | false |
| 2 | `accessHash` | `int64` | false | false |
| 3 | `name` | `string` | false | false |

### LoadFullUsers

- RPC: `bale.users.v1.Users/LoadFullUsers`
- Request alias: `eo`; response alias: `es`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `userPeers` | `m.Uw` | true | false |

### GetFullUser

- RPC: `bale.users.v1.Users/GetFullUser`
- Request alias: `tM`; response alias: `tU`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `m.Uw` | false | false |

### GetUsersDefaultCardNumber

- RPC: `bale.users.v1.Users/GetUsersDefaultCardNumber`
- Request alias: `tP`; response alias: `tO`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### LoadFullUsersSequentially

- RPC: `bale.users.v1.Users/LoadFullUsersSequentially`
- Request alias: `eo`; response alias: `es`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `userPeers` | `m.Uw` | true | false |

### LoadAvatars

- RPC: `bale.users.v1.Users/LoadAvatars`
- Request alias: `ec`; response alias: `ed`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `m.Uw` | false | false |

### AddCard

- RPC: `bale.users.v1.Users/AddCard`
- Request alias: `eh`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `bankCode` | `string` | false | false |

### BlockUser

- RPC: `bale.users.v1.Users/BlockUser`
- Request alias: `eg`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `m.Uw` | false | false |

### UnblockUser

- RPC: `bale.users.v1.Users/UnblockUser`
- Request alias: `eb`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peer` | `m.Uw` | false | false |

### LoadBlockedUsers

- RPC: `bale.users.v1.Users/LoadBlockedUsers`
- Request alias: `e_`; response alias: `eE`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### NotifyAboutDeviceInfo

- RPC: `bale.users.v1.Users/NotifyAboutDeviceInfo`
- Request alias: `eq`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 2 | `timeZone` | `h.hU` | false | true |

### ChangeDefaultCardNumber

- RPC: `bale.users.v1.Users/ChangeDefaultCardNumber`
- Request alias: `eZ`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `defaultCardNumber` | `h.hU` | false | true |

### RemoveDefaultCardNumber

- RPC: `bale.users.v1.Users/RemoveDefaultCardNumber`
- Request alias: `eQ`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### ImportContacts

- RPC: `bale.users.v1.Users/ImportContacts`
- Request alias: `e1`; response alias: `e3`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `phones` | `b.j6` | true | false |

### GetContacts

- RPC: `bale.users.v1.Users/GetContacts`
- Request alias: `e5`; response alias: `e6`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `contactsHash` | `string` | false | false |

### RemoveContact

- RPC: `bale.users.v1.Users/RemoveContact`
- Request alias: `e9`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `uid` | `int32` | false | false |
| 2 | `accessHash` | `int64` | false | false |

### AddContact

- RPC: `bale.users.v1.Users/AddContact`
- Request alias: `tt`; response alias: `g.B_`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `uid` | `int32` | false | false |
| 2 | `accessHash` | `int64` | false | false |

### SearchContacts

- RPC: `bale.users.v1.Users/SearchContacts`
- Request alias: `tg`; response alias: `tb`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `request` | `string` | false | false |

### LoadUsers

- RPC: `bale.users.v1.Users/LoadUsers`
- Request alias: `td`; response alias: `th`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `peers` | `m.Uw` | true | false |

### GetUserPrivacyStatus

- RPC: `bale.users.v1.Users/GetUserPrivacyStatus`
- Request alias: `t_`; response alias: `tE`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `userId` | `int32` | false | false |
| 2 | `type` | `int32` | false | false |

### SetUserPrivacyStatus

- RPC: `bale.users.v1.Users/SetUserPrivacyStatus`
- Request alias: `tw`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `userId` | `int32` | false | false |
| 2 | `type` | `int32` | false | false |
| 3 | `status` | `int32` | false | false |

### GetUserFullPrivacy

- RPC: `bale.users.v1.Users/GetUserFullPrivacy`
- Request alias: `tT`; response alias: `tI`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `userId` | `int32` | false | false |

### ResetContacts

- RPC: `bale.users.v1.Users/ResetContacts`
- Request alias: `tF`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| | No fields recovered | | | |

### IsNameAllowed

- RPC: `bale.users.v1.Users/IsNameAllowed`
- Request alias: `tV`; response alias: `g.Em`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `name` | `string` | false | false |

### ChangePhoneNumber

- RPC: `bale.users.v1.Users/ChangePhoneNumber`
- Request alias: `tB`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `phoneNumber` | `int64` | false | false |

### ConfirmPhoneNumber

- RPC: `bale.users.v1.Users/ConfirmPhoneNumber`
- Request alias: `tH`; response alias: `g.Ou`
- Streaming: request=false, response=false

| # | Request field | Type | Repeated | Wrapper |
|---:|---|---|---|---|
| 1 | `code` | `string` | false | false |
