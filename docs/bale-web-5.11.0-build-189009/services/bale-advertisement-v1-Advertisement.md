# bale.advertisement.v1.Advertisement

Bale Web 5.11.0 build 189009 — 123 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddCustomIncome

- **RPC:** `bale.advertisement.v1.Advertisement/AddCustomIncome`
- **Purpose:** Add Custom Income through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/AddCustomIncome` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `type` | `int32` | type. |
| 2 | `amount` | `int64` | amount. |
| 3 | `description` | `string` | description. |
| 4 | `customerUserId` | `int32` | customer User Id. |
| 5 | `customerName` | `string` | customer Name. |
| 6 | `paymentMethod` | `int32` | payment Method. |
| 7 | `paymentDate` | `int64` | payment Date. |
| 8 | `depositTrackingId` | `optional wrapper (hU)` | deposit Tracking Id. |
| 9 | `adId` | `optional wrapper (hU)` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## BuildAudienceQuery

- **RPC:** `bale.advertisement.v1.Advertisement/BuildAudienceQuery`
- **Purpose:** Build Audience Query through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/BuildAudienceQuery` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `definition` | `message (brF)` | definition. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CalculatePrice

- **RPC:** `bale.advertisement.v1.Advertisement/CalculatePrice`
- **Purpose:** Calculate Price through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CalculatePrice` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `spot` | `int32` | spot. |
| 2 | `viewCount` | `int64` | view Count. |
| 3 | `clickCount` | `int64` | click Count. |
| 4 | `link` | `string` | link. |
| 5 | `isInstant` | `bool` | is Instant. |
| 6 | `tag1` | `int32` | tag1. |
| 7 | `tag2` | `int32` | tag2. |
| 8 | `targeting` | `message (jEX)` | targeting. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeAccountState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeAccountState`
- **Purpose:** Change Account State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeAccountState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `state` | `int32` | state. |
| 2 | `ownerId` | `int32` | owner Id. |
| 3 | `reason` | `string` | reason. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeAdState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeAdState`
- **Purpose:** Change Ad State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeAdState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |
| 2 | `state` | `int32` | state. |
| 3 | `reason` | `string` | reason. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeBonusCodeState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeBonusCodeState`
- **Purpose:** Change Bonus Code State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeBonusCodeState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `code` | `string` | code. |
| 2 | `state` | `int32` | state. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeBusinessLicenseState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeBusinessLicenseState`
- **Purpose:** Change Business License State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeBusinessLicenseState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ownerId` | `int32` | owner Id. |
| 2 | `peerKey` | `string` | peer Key. |
| 3 | `licenseType` | `int32` | license Type. |
| 4 | `status` | `int32` | status. |
| 5 | `rejectionReason` | `string` | rejection Reason. |
| 6 | `expiresAt` | `int64` | expires At. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeCampaignContentState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeCampaignContentState`
- **Purpose:** Change Campaign Content State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeCampaignContentState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `campaignId` | `string` | campaign Id. |
| 2 | `state` | `int32` | state. |
| 3 | `reason` | `string` | reason. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeCampaignState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeCampaignState`
- **Purpose:** Change Campaign State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeCampaignState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `campaignId` | `string` | campaign Id. |
| 2 | `state` | `int32` | state. |
| 3 | `rejectionReason` | `string` | rejection Reason. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeChannelIncomeOwner

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeChannelIncomeOwner`
- **Purpose:** Change Channel Income Owner through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeChannelIncomeOwner` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeChannelShowAdPermissions

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeChannelShowAdPermissions`
- **Purpose:** Change Channel Show Ad Permissions through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeChannelShowAdPermissions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeStatusDialogAdOrder

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeStatusDialogAdOrder`
- **Purpose:** Change Status Dialog Ad Order through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeStatusDialogAdOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `targetStatus` | `int32` | target Status. |
| 3 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 4 | `rejectionReason` | `optional wrapper (hU)` | rejection Reason. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChangeUserDataState

- **RPC:** `bale.advertisement.v1.Advertisement/ChangeUserDataState`
- **Purpose:** Change User Data State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChangeUserDataState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ownerId` | `int32` | owner Id. |
| 2 | `state` | `int32` | state. |
| 3 | `reason` | `int32` | reason. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ChannelIncomeGetCredit

- **RPC:** `bale.advertisement.v1.Advertisement/ChannelIncomeGetCredit`
- **Purpose:** Channel Income Get Credit through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ChannelIncomeGetCredit` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ConvertIncome

- **RPC:** `bale.advertisement.v1.Advertisement/ConvertIncome`
- **Purpose:** Convert Income through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ConvertIncome` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `convertToPoints` | `message (UOI)` | convert To Points. |
| 2 | `convertToGiftPacket` | `message (v81)` | convert To Gift Packet. |
| 3 | `convertToGiftPacketForChannelOwner` | `message (Cmw)` | convert To Gift Packet For Channel Owner. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateAd

- **RPC:** `bale.advertisement.v1.Advertisement/CreateAd`
- **Purpose:** Create Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adData` | `message (qGf)` | ad Data. |
| 2 | `price` | `int64` | price. |
| 3 | `depositTrackingId` | `optional wrapper (hU)` | deposit Tracking Id. |
| 4 | `paymentMethod` | `int32` | payment Method. |
| 5 | `paymentDate` | `optional wrapper (j1)` | payment Date. |
| 6 | `isPinBanner` | `optional wrapper (_t)` | is Pin Banner. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateAndStartChannelAd

- **RPC:** `bale.advertisement.v1.Advertisement/CreateAndStartChannelAd`
- **Purpose:** Create And Start Channel Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateAndStartChannelAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `title` | `string` | title. |
| 2 | `description` | `string` | description. |
| 3 | `link` | `string` | link. |
| 4 | `platform` | `int32` | platform. |
| 5 | `viewCount` | `int32` | view Count. |
| 6 | `clickCount` | `int32` | click Count. |
| 7 | `startTime` | `int64` | start Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateAutomatedAudience

- **RPC:** `bale.advertisement.v1.Advertisement/CreateAutomatedAudience`
- **Purpose:** Create Automated Audience through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateAutomatedAudience` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `definition` | `message (brF)` | definition. |
| 3 | `randomGroups` | `message (N1l)` | random Groups. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateBaleDialogCustomAd

- **RPC:** `bale.advertisement.v1.Advertisement/CreateBaleDialogCustomAd`
- **Purpose:** Create Bale Dialog Custom Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateBaleDialogCustomAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pic` | `string` | pic. |
| 2 | `title` | `string` | title. |
| 3 | `description` | `string` | description. |
| 4 | `link` | `string` | link. |
| 5 | `platform` | `int32` | platform. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateBonusCode

- **RPC:** `bale.advertisement.v1.Advertisement/CreateBonusCode`
- **Purpose:** Create Bonus Code through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateBonusCode` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `data` | `message (BS3)` | data. |
| 2 | `autoGenerate` | `bool` | auto Generate. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateChannelIncomeFactor

- **RPC:** `bale.advertisement.v1.Advertisement/CreateChannelIncomeFactor`
- **Purpose:** Create Channel Income Factor through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateChannelIncomeFactor` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |
| 2 | `year` | `int32` | year. |
| 3 | `month` | `int32` | month. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## CreateCustomCampaignPackage

- **RPC:** `bale.advertisement.v1.Advertisement/CreateCustomCampaignPackage`
- **Purpose:** Create Custom Campaign Package through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/CreateCustomCampaignPackage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userId` | `int32` | Numeric user identifier. |
| 2 | `baseCredit` | `int64` | base Credit. |
| 3 | `creditExpireDays` | `int32` | credit Expire Days. |
| 4 | `campaignDailyCapacity` | `int64` | campaign Daily Capacity. |
| 5 | `allowedConcurrentCampaign` | `int32` | allowed Concurrent Campaign. |
| 6 | `audienceId` | `int32` | audience Id. |
| 7 | `campaignViewCoef` | `int32` | campaign View Coef. |
| 8 | `campaignClickCoef` | `int32` | campaign Click Coef. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## DeleteCustomIncome

- **RPC:** `bale.advertisement.v1.Advertisement/DeleteCustomIncome`
- **Purpose:** Delete Custom Income through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/DeleteCustomIncome` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## EditAccount

- **RPC:** `bale.advertisement.v1.Advertisement/EditAccount`
- **Purpose:** Edit Account through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/EditAccount` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `account` | `message (akY)` | account. |
| 2 | `isRestoreExpiredCredit` | `bool` | is Restore Expired Credit. |
| 3 | `depositTrackingId` | `optional wrapper (hU)` | deposit Tracking Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## EditCampaignAd

- **RPC:** `bale.advertisement.v1.Advertisement/EditCampaignAd`
- **Purpose:** Edit Campaign Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/EditCampaignAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ad` | `message (CXz)` | ad. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## EditCampaignContent

- **RPC:** `bale.advertisement.v1.Advertisement/EditCampaignContent`
- **Purpose:** Edit Campaign Content through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/EditCampaignContent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `campaign` | `message (asx)` | campaign. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## EstimateChannelSponsoredIncome

- **RPC:** `bale.advertisement.v1.Advertisement/EstimateChannelSponsoredIncome`
- **Purpose:** Estimate Channel Sponsored Income through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/EstimateChannelSponsoredIncome` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## FinishAd

- **RPC:** `bale.advertisement.v1.Advertisement/FinishAd`
- **Purpose:** Finish Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/FinishAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## FinishAdV2

- **RPC:** `bale.advertisement.v1.Advertisement/FinishAdV2`
- **Purpose:** Finish Ad V2 through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/FinishAdV2` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## FinishChannelAd

- **RPC:** `bale.advertisement.v1.Advertisement/FinishChannelAd`
- **Purpose:** Finish Channel Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/FinishChannelAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAccountData

- **RPC:** `bale.advertisement.v1.Advertisement/GetAccountData`
- **Purpose:** Get Account Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAccountData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ownerId` | `int32` | owner Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAccounts

- **RPC:** `bale.advertisement.v1.Advertisement/GetAccounts`
- **Purpose:** Get Accounts through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAccounts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pageData` | `message (vD3)` | page Data. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAccountsByState

- **RPC:** `bale.advertisement.v1.Advertisement/GetAccountsByState`
- **Purpose:** Get Accounts By State through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAccountsByState` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `state` | `int32` | state. |
| 2 | `pageData` | `message (vD3)` | page Data. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetActiveAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetActiveAds`
- **Purpose:** Get Active Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetActiveAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetActiveChannelAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetActiveChannelAds`
- **Purpose:** Get Active Channel Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetActiveChannelAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdData

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdData`
- **Purpose:** Get Ad Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdDetail

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdDetail`
- **Purpose:** Get Ad Detail through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdDetail` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `title` | `string` | title. |
| 2 | `from` | `int64` | from. |
| 3 | `to` | `int64` | to. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdProvider

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdProvider`
- **Purpose:** Get Ad Provider through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdProvider` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |
| 2 | `adType` | `int32` | ad Type. |
| 3 | `adSpot` | `int32` | ad Spot. |
| 4 | `adCount` | `int64` | ad Count. |
| 5 | `includeNonZeroPlacements` | `optional wrapper (_t)` | include Non Zero Placements. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdReport

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdReport`
- **Purpose:** Get Ad Report through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdReport` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdReportV2

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdReportV2`
- **Purpose:** Get Ad Report V2 through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdReportV2` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdsBySpotAndPlatform

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdsBySpotAndPlatform`
- **Purpose:** Get Ads By Spot And Platform through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdsBySpotAndPlatform` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `spot` | `int32` | spot. |
| 2 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAdsByStateAndSpot

- **RPC:** `bale.advertisement.v1.Advertisement/GetAdsByStateAndSpot`
- **Purpose:** Get Ads By State And Spot through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAdsByStateAndSpot` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 2 | `state` | `int32` | state. |
| 3 | `spot` | `int32` | spot. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAllChannelIncomesFactor

- **RPC:** `bale.advertisement.v1.Advertisement/GetAllChannelIncomesFactor`
- **Purpose:** Get All Channel Incomes Factor through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAllChannelIncomesFactor` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `year` | `int32` | year. |
| 2 | `month` | `int32` | month. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAllPaymentHistory

- **RPC:** `bale.advertisement.v1.Advertisement/GetAllPaymentHistory`
- **Purpose:** Get All Payment History through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAllPaymentHistory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `startDate` | `int64` | start Date. |
| 2 | `endDate` | `int64` | end Date. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAvailableCampaignStartDate

- **RPC:** `bale.advertisement.v1.Advertisement/GetAvailableCampaignStartDate`
- **Purpose:** Get Available Campaign Start Date through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAvailableCampaignStartDate` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAwaitingToShowAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetAwaitingToShowAds`
- **Purpose:** Get Awaiting To Show Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAwaitingToShowAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetAwaitingToShowChannelAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetAwaitingToShowChannelAds`
- **Purpose:** Get Awaiting To Show Channel Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetAwaitingToShowChannelAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetBaleCustomAd

- **RPC:** `bale.advertisement.v1.Advertisement/GetBaleCustomAd`
- **Purpose:** Get Bale Custom Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetBaleCustomAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetBonusCodeData

- **RPC:** `bale.advertisement.v1.Advertisement/GetBonusCodeData`
- **Purpose:** Get Bonus Code Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetBonusCodeData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `code` | `string` | code. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetBonusCodes

- **RPC:** `bale.advertisement.v1.Advertisement/GetBonusCodes`
- **Purpose:** Get Bonus Codes through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetBonusCodes` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pageData` | `message (vD3)` | page Data. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetBusinessAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetBusinessAds`
- **Purpose:** Get Business Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetBusinessAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 2 | `state` | `int32` | state. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetBusinessLicenses

- **RPC:** `bale.advertisement.v1.Advertisement/GetBusinessLicenses`
- **Purpose:** Get Business Licenses through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetBusinessLicenses` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userId` | `int32` | Numeric user identifier. |
| 2 | `status` | `int32` | status. |
| 3 | `pagingData` | `message (vD3)` | paging Data. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetBusinessLicensesByPeer

- **RPC:** `bale.advertisement.v1.Advertisement/GetBusinessLicensesByPeer`
- **Purpose:** Get Business Licenses By Peer through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetBusinessLicensesByPeer` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `link` | `string` | link. |
| 2 | `ownerId` | `int32` | owner Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCRMIssues

- **RPC:** `bale.advertisement.v1.Advertisement/GetCRMIssues`
- **Purpose:** Get CRM Issues through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCRMIssues` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCampaignAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetCampaignAds`
- **Purpose:** Get Campaign Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCampaignAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 2 | `state` | `int32` | state. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCampaignContentById

- **RPC:** `bale.advertisement.v1.Advertisement/GetCampaignContentById`
- **Purpose:** Get Campaign Content By Id through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCampaignContentById` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `campaignId` | `string` | campaign Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCampaignContents

- **RPC:** `bale.advertisement.v1.Advertisement/GetCampaignContents`
- **Purpose:** Get Campaign Contents through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCampaignContents` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 2 | `state` | `int32` | state. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCampaignData

- **RPC:** `bale.advertisement.v1.Advertisement/GetCampaignData`
- **Purpose:** Get Campaign Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCampaignData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `campaignId` | `string` | campaign Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelAds`
- **Purpose:** Get Channel Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `message (L0)` | group Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelEarnMoneyInfo

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelEarnMoneyInfo`
- **Purpose:** Get Channel Earn Money Info through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelEarnMoneyInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `message (L0)` | group Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelEarnMoneyStatus

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelEarnMoneyStatus`
- **Purpose:** Get Channel Earn Money Status through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelEarnMoneyStatus` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `message (L0)` | group Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelGraphReport

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelGraphReport`
- **Purpose:** Get Channel Graph Report through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelGraphReport` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |
| 2 | `startTime` | `int64` | start Time. |
| 3 | `endTime` | `int64` | end Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelIncomeReport

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelIncomeReport`
- **Purpose:** Get Channel Income Report through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelIncomeReport` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelOwnerBankInformation

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelOwnerBankInformation`
- **Purpose:** Get Channel Owner Bank Information through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelOwnerBankInformation` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `message (wX)` | channel Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelShowAdCategoryFilter

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelShowAdCategoryFilter`
- **Purpose:** Get Channel Show Ad Category Filter through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelShowAdCategoryFilter` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelShowAdPermissions

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelShowAdPermissions`
- **Purpose:** Get Channel Show Ad Permissions through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelShowAdPermissions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelSponsoredIncomeReport

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelSponsoredIncomeReport`
- **Purpose:** Get Channel Sponsored Income Report through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelSponsoredIncomeReport` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |
| 2 | `startTime` | `int64` | start Time. |
| 3 | `endTime` | `int64` | end Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelUndepositedIncomes

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelUndepositedIncomes`
- **Purpose:** Get Channel Undeposited Incomes through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelUndepositedIncomes` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `year` | `int32` | year. |
| 2 | `month` | `int32` | month. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetChannelsViewReport

- **RPC:** `bale.advertisement.v1.Advertisement/GetChannelsViewReport`
- **Purpose:** Get Channels View Report through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetChannelsViewReport` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `startTime` | `int64` | start Time. |
| 3 | `endTime` | `int64` | end Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetConfig

- **RPC:** `bale.advertisement.v1.Advertisement/GetConfig`
- **Purpose:** Get Config through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetConfig` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCreditHistory

- **RPC:** `bale.advertisement.v1.Advertisement/GetCreditHistory`
- **Purpose:** Get Credit History through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCreditHistory` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ownerId` | `int32` | owner Id. |
| 2 | `startTime` | `int64` | start Time. |
| 3 | `endTime` | `int64` | end Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCreditableAccounts

- **RPC:** `bale.advertisement.v1.Advertisement/GetCreditableAccounts`
- **Purpose:** Get Creditable Accounts through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCreditableAccounts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pageData` | `message (vD3)` | page Data. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetCustomIncomes

- **RPC:** `bale.advertisement.v1.Advertisement/GetCustomIncomes`
- **Purpose:** Get Custom Incomes through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetCustomIncomes` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `startTime` | `int64` | start Time. |
| 2 | `endTime` | `int64` | end Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetDialogAdOrderDetails

- **RPC:** `bale.advertisement.v1.Advertisement/GetDialogAdOrderDetails`
- **Purpose:** Get Dialog Ad Order Details through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetDialogAdOrderDetails` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetDialogAdOrderPaymentToken

- **RPC:** `bale.advertisement.v1.Advertisement/GetDialogAdOrderPaymentToken`
- **Purpose:** Get Dialog Ad Order Payment Token through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetDialogAdOrderPaymentToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `rialAmount` | `int64` | rial Amount. |
| 3 | `coinAmount` | `int64` | coin Amount. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetFactorEligibleAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetFactorEligibleAds`
- **Purpose:** Get Factor Eligible Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetFactorEligibleAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `tBegin` | `int64` | t Begin. |
| 2 | `tEnd` | `int64` | t End. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetInvoiceContent

- **RPC:** `bale.advertisement.v1.Advertisement/GetInvoiceContent`
- **Purpose:** Get Invoice Content through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetInvoiceContent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `invoiceRequestId` | `string` | invoice Request Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetLegalOrgChannels

- **RPC:** `bale.advertisement.v1.Advertisement/GetLegalOrgChannels`
- **Purpose:** Get Legal Org Channels through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetLegalOrgChannels` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetMyContactPopularChannels

- **RPC:** `bale.advertisement.v1.Advertisement/GetMyContactPopularChannels`
- **Purpose:** Get My Contact Popular Channels through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetMyContactPopularChannels` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetOnBoardingChannels

- **RPC:** `bale.advertisement.v1.Advertisement/GetOnBoardingChannels`
- **Purpose:** Get On Boarding Channels through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetOnBoardingChannels` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetOnboardingPeers

- **RPC:** `bale.advertisement.v1.Advertisement/GetOnboardingPeers`
- **Purpose:** Get Onboarding Peers through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetOnboardingPeers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetOnboardingPosts

- **RPC:** `bale.advertisement.v1.Advertisement/GetOnboardingPosts`
- **Purpose:** Get Onboarding Posts through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetOnboardingPosts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `categoryId` | `int32` | category Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetOnboardingSpotData

- **RPC:** `bale.advertisement.v1.Advertisement/GetOnboardingSpotData`
- **Purpose:** Get Onboarding Spot Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetOnboardingSpotData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `onboardingSpot` | `int32` | onboarding Spot. |
| 2 | `suggestedPeerType` | `int32` | suggested Peer Type. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetPaidAdsByTime

- **RPC:** `bale.advertisement.v1.Advertisement/GetPaidAdsByTime`
- **Purpose:** Get Paid Ads By Time through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetPaidAdsByTime` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 4 | `startTime` | `int64` | start Time. |
| 5 | `endTime` | `int64` | end Time. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetPaymentData

- **RPC:** `bale.advertisement.v1.Advertisement/GetPaymentData`
- **Purpose:** Get Payment Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetPaymentData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetPendingBusinessLicenses

- **RPC:** `bale.advertisement.v1.Advertisement/GetPendingBusinessLicenses`
- **Purpose:** Get Pending Business Licenses through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetPendingBusinessLicenses` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetPeriodCapacityData

- **RPC:** `bale.advertisement.v1.Advertisement/GetPeriodCapacityData`
- **Purpose:** Get Period Capacity Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetPeriodCapacityData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `beginDate` | `int64` | begin Date. |
| 2 | `endDate` | `int64` | end Date. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetUserAds

- **RPC:** `bale.advertisement.v1.Advertisement/GetUserAds`
- **Purpose:** Get User Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetUserAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 2 | `userId` | `int32` | Numeric user identifier. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetUserAuthData

- **RPC:** `bale.advertisement.v1.Advertisement/GetUserAuthData`
- **Purpose:** Get User Auth Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetUserAuthData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `message (wX)` | channel Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetUserCampaigns

- **RPC:** `bale.advertisement.v1.Advertisement/GetUserCampaigns`
- **Purpose:** Get User Campaigns through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetUserCampaigns` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `pagingData` | `message (vD3)` | paging Data. |
| 2 | `userId` | `int32` | Numeric user identifier. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetUserOnboardingScenario

- **RPC:** `bale.advertisement.v1.Advertisement/GetUserOnboardingScenario`
- **Purpose:** Get User Onboarding Scenario through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetUserOnboardingScenario` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetUserStatus

- **RPC:** `bale.advertisement.v1.Advertisement/GetUserStatus`
- **Purpose:** Get User Status through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetUserStatus` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userId` | `int64` | Numeric user identifier. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## GetVODContents

- **RPC:** `bale.advertisement.v1.Advertisement/GetVODContents`
- **Purpose:** Get VOD Contents through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/GetVODContents` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## MergeCustomIncomeRecords

- **RPC:** `bale.advertisement.v1.Advertisement/MergeCustomIncomeRecords`
- **Purpose:** Merge Custom Income Records through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/MergeCustomIncomeRecords` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## MergeIncreaseCreditRecords

- **RPC:** `bale.advertisement.v1.Advertisement/MergeIncreaseCreditRecords`
- **Purpose:** Merge Increase Credit Records through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/MergeIncreaseCreditRecords` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## ModifyCapacity

- **RPC:** `bale.advertisement.v1.Advertisement/ModifyCapacity`
- **Purpose:** Modify Capacity through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/ModifyCapacity` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |
| 2 | `val` | `int32` | val. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## RegisterForEarnMoney

- **RPC:** `bale.advertisement.v1.Advertisement/RegisterForEarnMoney`
- **Purpose:** Register For Earn Money through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/RegisterForEarnMoney` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `info` | `message (Ysq)` | info. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## RetryFailedAutoSentInvoice

- **RPC:** `bale.advertisement.v1.Advertisement/RetryFailedAutoSentInvoice`
- **Purpose:** Retry Failed Auto Sent Invoice through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/RetryFailedAutoSentInvoice` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `failedInvoiceRequestId` | `string` | failed Invoice Request Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SendAdminMessage

- **RPC:** `bale.advertisement.v1.Advertisement/SendAdminMessage`
- **Purpose:** Send Admin Message through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SendAdminMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `receiver` | `int32` | receiver. |
| 2 | `messageText` | `string` | message Text. |
| 3 | `fileId` | `int64` | Server file identifier. |
| 4 | `fileName` | `string` | file Name. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SendFactorMessage

- **RPC:** `bale.advertisement.v1.Advertisement/SendFactorMessage`
- **Purpose:** Send Factor Message through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SendFactorMessage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `int32` | channel Id. |
| 2 | `messageText` | `string` | message Text. |
| 3 | `fileId` | `int64` | Server file identifier. |
| 4 | `fileName` | `string` | file Name. |
| 5 | `year` | `int32` | year. |
| 6 | `month` | `int32` | month. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SendInvoiceForPaymentHistoryRecord

- **RPC:** `bale.advertisement.v1.Advertisement/SendInvoiceForPaymentHistoryRecord`
- **Purpose:** Send Invoice For Payment History Record through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SendInvoiceForPaymentHistoryRecord` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `recordId` | `string` | record Id. |
| 2 | `depositTrackingId` | `optional wrapper (hU)` | deposit Tracking Id. |
| 3 | `paymentHistoryType` | `int32` | payment History Type. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SendLegalOrgChannelIncome

- **RPC:** `bale.advertisement.v1.Advertisement/SendLegalOrgChannelIncome`
- **Purpose:** Send Legal Org Channel Income through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SendLegalOrgChannelIncome` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `int32` | channel Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetAdTarget

- **RPC:** `bale.advertisement.v1.Advertisement/SetAdTarget`
- **Purpose:** Set Ad Target through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetAdTarget` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |
| 2 | `targeting` | `message (jEX)` | targeting. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetCapacityMaxViews

- **RPC:** `bale.advertisement.v1.Advertisement/SetCapacityMaxViews`
- **Purpose:** Set Capacity Max Views through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetCapacityMaxViews` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `data` | `repeated message (BWA)` | data. |
| 2 | `spot` | `int32` | spot. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetChannelIncomeSharePercent

- **RPC:** `bale.advertisement.v1.Advertisement/SetChannelIncomeSharePercent`
- **Purpose:** Set Channel Income Share Percent through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetChannelIncomeSharePercent` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |
| 2 | `percent` | `int32` | percent. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetChannelInvoiceInfo

- **RPC:** `bale.advertisement.v1.Advertisement/SetChannelInvoiceInfo`
- **Purpose:** Set Channel Invoice Info through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetChannelInvoiceInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peerId` | `message (wX)` | peer Id. |
| 2 | `nationalCode` | `string` | national Code. |
| 3 | `address` | `string` | address. |
| 4 | `postalCode` | `string` | postal Code. |
| 5 | `name` | `string` | Display name. |
| 6 | `tag1` | `int32` | tag1. |
| 7 | `tag2` | `int32` | tag2. |
| 8 | `birthDate` | `string` | birth Date. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetChannelOwnerBankInformation

- **RPC:** `bale.advertisement.v1.Advertisement/SetChannelOwnerBankInformation`
- **Purpose:** Set Channel Owner Bank Information through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetChannelOwnerBankInformation` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `message (wX)` | channel Id. |
| 2 | `nationalCode` | `string` | national Code. |
| 3 | `birthDate` | `string` | birth Date. |
| 4 | `address` | `string` | address. |
| 5 | `postalCode` | `string` | postal Code. |
| 6 | `melliAccountNumber` | `string` | melli Account Number. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetOnBoardingChannels

- **RPC:** `bale.advertisement.v1.Advertisement/SetOnBoardingChannels`
- **Purpose:** Set On Boarding Channels through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetOnBoardingChannels` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channels` | `repeated message (VdV)` | channels. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SetUserAuthData

- **RPC:** `bale.advertisement.v1.Advertisement/SetUserAuthData`
- **Purpose:** Set User Auth Data through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SetUserAuthData` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `channelId` | `message (wX)` | channel Id. |
| 2 | `nationalCode` | `string` | national Code. |
| 3 | `birthDate` | `string` | birth Date. |
| 4 | `address` | `string` | address. |
| 5 | `postalCode` | `string` | postal Code. |
| 6 | `melliAccountNumber` | `string` | melli Account Number. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## StartAd

- **RPC:** `bale.advertisement.v1.Advertisement/StartAd`
- **Purpose:** Start Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/StartAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |
| 2 | `startTime` | `int64` | start Time. |
| 3 | `platform` | `int32` | platform. |
| 4 | `autoFinish` | `bool` | auto Finish. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## StartBaleCustomAd

- **RPC:** `bale.advertisement.v1.Advertisement/StartBaleCustomAd`
- **Purpose:** Start Bale Custom Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/StartBaleCustomAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `platform` | `int32` | platform. |
| 3 | `pic` | `string` | pic. |
| 4 | `title` | `string` | title. |
| 5 | `description` | `string` | description. |
| 6 | `link` | `string` | link. |
| 7 | `startTime` | `int64` | start Time. |
| 8 | `viewCount` | `int32` | view Count. |
| 9 | `clickCount` | `int32` | click Count. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## StartChannelAdFromOrder

- **RPC:** `bale.advertisement.v1.Advertisement/StartChannelAdFromOrder`
- **Purpose:** Start Channel Ad From Order through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/StartChannelAdFromOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `title` | `string` | title. |
| 3 | `description` | `string` | description. |
| 4 | `link` | `string` | link. |
| 5 | `startTime` | `int64` | start Time. |
| 6 | `viewCount` | `int32` | view Count. |
| 7 | `clickCount` | `int32` | click Count. |
| 8 | `platform` | `int32` | platform. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## StartFromOrder

- **RPC:** `bale.advertisement.v1.Advertisement/StartFromOrder`
- **Purpose:** Start From Order through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/StartFromOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `platform` | `int32` | platform. |
| 3 | `pic` | `string` | pic. |
| 4 | `title` | `string` | title. |
| 5 | `description` | `string` | description. |
| 6 | `link` | `string` | link. |
| 7 | `startTime` | `int64` | start Time. |
| 8 | `viewCount` | `int64` | view Count. |
| 9 | `clickCount` | `int64` | click Count. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## StopAllBaleCustomAds

- **RPC:** `bale.advertisement.v1.Advertisement/StopAllBaleCustomAds`
- **Purpose:** Stop All Bale Custom Ads through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/StopAllBaleCustomAds` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SubmitChannelAdOrder

- **RPC:** `bale.advertisement.v1.Advertisement/SubmitChannelAdOrder`
- **Purpose:** Submit Channel Ad Order through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SubmitChannelAdOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `order` | `message (za7)` | order. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SubmitDialogAdOrder

- **RPC:** `bale.advertisement.v1.Advertisement/SubmitDialogAdOrder`
- **Purpose:** Submit Dialog Ad Order through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SubmitDialogAdOrder` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `dialogAdOrder` | `message (i6b)` | dialog Ad Order. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## SubmitPhotoForBaleCustomAd

- **RPC:** `bale.advertisement.v1.Advertisement/SubmitPhotoForBaleCustomAd`
- **Purpose:** Submit Photo For Bale Custom Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/SubmitPhotoForBaleCustomAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `adId` | `string` | ad Id. |
| 2 | `pic` | `string` | pic. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## UpdateBusinessAd

- **RPC:** `bale.advertisement.v1.Advertisement/UpdateBusinessAd`
- **Purpose:** Update Business Ad through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/UpdateBusinessAd` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `updatedAd` | `message (CDn)` | updated Ad. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## UpdateCRMIssue

- **RPC:** `bale.advertisement.v1.Advertisement/UpdateCRMIssue`
- **Purpose:** Update CRM Issue through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/UpdateCRMIssue` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## UpdateClick

- **RPC:** `bale.advertisement.v1.Advertisement/UpdateClick`
- **Purpose:** Update Click through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/UpdateClick` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `count` | `int32` | count. |
| 3 | `peer` | `message (Cu)` | Target user, group, channel, or bot peer object. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## UpdateGroupStatus

- **RPC:** `bale.advertisement.v1.Advertisement/UpdateGroupStatus`
- **Purpose:** Update Group Status through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/UpdateGroupStatus` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `groupId` | `message (L0)` | group Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## UpdateView

- **RPC:** `bale.advertisement.v1.Advertisement/UpdateView`
- **Purpose:** Update View through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/UpdateView` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `string` | id. |
| 2 | `count` | `int32` | count. |
| 3 | `peerId` | `message (wX)` | peer Id. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.

## UploadFile

- **RPC:** `bale.advertisement.v1.Advertisement/UploadFile`
- **Purpose:** Upload File through bale.advertisement.v1.Advertisement. Provides advertisements and view reporting.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.advertisement.v1.Advertisement/UploadFile` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `content` | `bytes` | content. |
| 2 | `fileType` | `string` | file Type. |
| 3 | `filename` | `string` | filename. |

**Evidence:** `5262.723d3acc19.js` — client protobuf descriptor and request encoder.
