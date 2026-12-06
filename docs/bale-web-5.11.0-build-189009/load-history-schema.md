# LoadHistory: web usage and schema

RPC: `bale.messaging.v2.Messaging/LoadHistory`
Source: Bale Web 5.11.0 build 189009, JavaScript encoders/decoders plus Playwright WebSocket capture.

## How Bale Web uses it

The shared messaging executor calls:

```javascript
api.LoadHistory({
  peer: Peer,
  date,
  limit,
  loadMode,
  optimizations: [],
})
```

Opening a chat loads the latest page. A captured request used:

```text
peer: { type: 1, id: <user id> }
date: 18446744073709551615 (2^64 - 1)
loadMode: 2
limit: 40
optimizations: explicitly present as an empty packed field (field 6)
```

The Python client previously used `date=0` and omitted the empty optimizations field, causing a response containing only `reactionsFilled`. After matching the web request, Saved Messages and another private chat each returned five requested messages.

## Request

| # | Field | Type | Meaning |
|---:|---|---|---|
| 1 | `peer` | `Peer` | Chat whose history is requested |
| 2 | `date` | `int64` | Pagination boundary; latest page uses `2^64−1` |
| 4 | `loadMode` | `int32` | History direction/mode; latest-page capture uses `2` |
| 5 | `limit` | `int32` | Maximum messages; web uses 40 on initial load |
| 6 | `optimizations` | packed repeated `int32` | Must be present even when empty for normal web behavior |

## Response

| # | Field | Type | Meaning |
|---:|---|---|---|
| 1 | `history` | repeated `MessageContainer` | Message page |
| 2 | `users` | repeated `User` | Related user records |
| 3 | `userPeers` | repeated `UserOutPeer` | User resolution data |
| 4 | `groups` | repeated `Group` | Related group/channel records |
| 5 | `groupPeers` | repeated `GroupOutPeer` | Group/channel resolution data |
| 6 | `reactionsFilled` | `bool` | Reaction state flag; this alone indicates an empty/incompatible history response |

## MessageContainer (`NNI`)

| # | Field | Type |
|---:|---|---|
| 1 | `senderUid` | `int32` |
| 2 | `rid` | `int64` |
| 3 | `date` | `int64` |
| 4 | `message` | `Message` |
| 5 | `state` | `int32` |
| 6 | `reactions` | repeated `Reaction` |
| 7 | `attribute` | `MessageAttributes` |
| 8 | `quotedMessage` | `QuotedMessage` |
| 9 | `seq` | `Int64Value` |
| 10 | `previousMessageId` | `MessageId` |
| 11 | `nextMessageId` | `MessageId` |
| 12 | `editedAt` | `Int64Value` |
| 13 | `editorUserId` | `Int32Value` |
| 14 | `groupedId` | `Int64Value` |
| 15 | `hasComment` | `BoolValue` |
| 16 | `replies` | `RepliesInfo` |
| 17 | `replyToTopId` | `MessageId` |
| 19 | `authorSign` | `StringValue` |

`RepliesInfo` contains `repliesCount` (1), `recentRepliers` (2), and `lastMessage` (3).

## Message content union (`Message`, alias `QBZ`/`ea`)

| # | Field | # | Field |
|---:|---|---:|---|
| 1 | `bankMessage` | 18 | `premiumMessage` |
| 2 | `binaryMessage` | 19 | `newPremiumMessage` |
| 3 | `deletedMessage` | 20 | `boughtPremiumMessage` |
| 4 | `documentMessage` | 21 | `advertisementMessage` |
| 5 | `emptyMessage` | 23 | `crowdFundingMessage` |
| 7 | `jsonMessage` | 24 | `animatedStickerMessage` |
| 8 | `nasimEncryptedMessage` | 25 | `bannedMessage` |
| 9 | `orderMessage` | 26 | `liveMessage` |
| 10 | `purchaseMessage` | 27 | `protectedMessage` |
| 11 | `serviceMessage` | 28 | `goldGiftPacketMessage` |
| 12 | `stickerMessage` | 29 | `pollMessage` |
| 13 | `templateMessage` | 30 | `longTextMessage` |
| 14 | `templateMessageResponse` | 31 | `streamedMessage` |
| 15 | `textMessage` | 100 | `story` |
| 16 | `unsupportedMessage` | | |
| 17 | `giftPacketMessage` | | |

`TextMessage` contains `text` (1), packed repeated `mentions` (2), `ext` (3), and `messageTag` (4). `DocumentMessage` is the media/document structure documented in `priority-live-evidence.md`.

## Peer schemas

```text
Peer:        1 type (1=user, 2=group, 3=channel), 2 id
UserOutPeer: 1 uid, 2 accessHash
GroupOutPeer: 1 groupId, 2 accessHash
ExPeer:      1 type, 2 id, 3 accessHash
```

The extracted schema is complete for the LoadHistory request, top-level response, MessageContainer, and content-union field selection. Every content-specific nested message is not reproduced here; those remain traceable through `priority-schemas.json` and the source bundles.
