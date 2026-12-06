# bale.users.v1.Users

Bale Web 5.11.0 build 189009 — 36 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## AddCard

- **RPC:** `bale.users.v1.Users/AddCard`
- **Purpose:** Add Card through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/AddCard` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `bankCode` | `string` | bank Code. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## AddContact

- **RPC:** `bale.users.v1.Users/AddContact`
- **Purpose:** Add Contact through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/AddContact` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

**How and why:** Adds an existing known user using uid and accessHash. The access hash proves the client is allowed to address that user.

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `uid` | `int32` | Numeric user or peer identifier. |
| 2 | `accessHash` | `int64` | Server-issued access value for the associated object. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## BlockUser

- **RPC:** `bale.users.v1.Users/BlockUser`
- **Purpose:** Block User through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/BlockUser` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Uw)` | Target user, group, channel, or bot peer object. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ChangeDefaultCardNumber

- **RPC:** `bale.users.v1.Users/ChangeDefaultCardNumber`
- **Purpose:** Change Default Card Number through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/ChangeDefaultCardNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `defaultCardNumber` | `optional wrapper (hU)` | default Card Number. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ChangePhoneNumber

- **RPC:** `bale.users.v1.Users/ChangePhoneNumber`
- **Purpose:** Change Phone Number through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/ChangePhoneNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `phoneNumber` | `int64` | Phone number in international numeric form, including country code. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## CheckNickName

- **RPC:** `bale.users.v1.Users/CheckNickName`
- **Purpose:** Check Nick Name through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/CheckNickName` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `nickname` | `string` | Public username without the @ prefix. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ConfirmPhoneNumber

- **RPC:** `bale.users.v1.Users/ConfirmPhoneNumber`
- **Purpose:** Confirm Phone Number through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/ConfirmPhoneNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `code` | `string` | code. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditAbout

- **RPC:** `bale.users.v1.Users/EditAbout`
- **Purpose:** Edit About through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditAbout` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `about` | `optional wrapper (hU)` | about. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditAvatar

- **RPC:** `bale.users.v1.Users/EditAvatar`
- **Purpose:** Edit Avatar through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditAvatar` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `fileLocation` | `message (KC)` | file Location. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditBirthDate

- **RPC:** `bale.users.v1.Users/EditBirthDate`
- **Purpose:** Edit Birth Date through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditBirthDate` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `date` | `int64` | Message or object timestamp; message IDs commonly combine date with rid. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditMyPreferredLanguages

- **RPC:** `bale.users.v1.Users/EditMyPreferredLanguages`
- **Purpose:** Edit My Preferred Languages through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditMyPreferredLanguages` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditMyTimeZone

- **RPC:** `bale.users.v1.Users/EditMyTimeZone`
- **Purpose:** Edit My Time Zone through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditMyTimeZone` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `tz` | `string` | tz. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditName

- **RPC:** `bale.users.v1.Users/EditName`
- **Purpose:** Edit Name through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditName` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `name` | `string` | Display name. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditNickName

- **RPC:** `bale.users.v1.Users/EditNickName`
- **Purpose:** Edit Nick Name through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditNickName` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `nickname` | `optional wrapper (hU)` | Public username without the @ prefix. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditSex

- **RPC:** `bale.users.v1.Users/EditSex`
- **Purpose:** Edit Sex through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditSex` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `sex` | `int32` | sex. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EditUserLocalName

- **RPC:** `bale.users.v1.Users/EditUserLocalName`
- **Purpose:** Edit User Local Name through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/EditUserLocalName` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `uid` | `int32` | Numeric user or peer identifier. |
| 2 | `accessHash` | `int64` | Server-issued access value for the associated object. |
| 3 | `name` | `string` | Display name. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetContacts

- **RPC:** `bale.users.v1.Users/GetContacts`
- **Purpose:** Get Contacts through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/GetContacts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `contactsHash` | `string` | contacts Hash. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetFullUser

- **RPC:** `bale.users.v1.Users/GetFullUser`
- **Purpose:** Get Full User through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/GetFullUser` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Uw)` | Target user, group, channel, or bot peer object. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetUserFullPrivacy

- **RPC:** `bale.users.v1.Users/GetUserFullPrivacy`
- **Purpose:** Get User Full Privacy through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/GetUserFullPrivacy` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userId` | `int32` | Numeric user identifier. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetUserPrivacyStatus

- **RPC:** `bale.users.v1.Users/GetUserPrivacyStatus`
- **Purpose:** Get User Privacy Status through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/GetUserPrivacyStatus` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userId` | `int32` | Numeric user identifier. |
| 2 | `type` | `int32` | type. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetUsersDefaultCardNumber

- **RPC:** `bale.users.v1.Users/GetUsersDefaultCardNumber`
- **Purpose:** Get Users Default Card Number through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/GetUsersDefaultCardNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `not_resolved`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ImportContacts

- **RPC:** `bale.users.v1.Users/ImportContacts`
- **Purpose:** Import Contacts through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/ImportContacts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered_and_live_confirmed`

**How and why:** Adds one or more phone-based contacts in a single batch. The web UI supplies one phones item with the full international phone number and required display name, plus optimizations: []. It then calls LoadUsers to refresh the added user.

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `phones` | `repeated message (j6)` | Contact records to import in one batch. |
| 3 | `optimizations` | `repeated int32 (packed)` | Protocol optimization flags; an empty list is the normal web-client default. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## IsNameAllowed

- **RPC:** `bale.users.v1.Users/IsNameAllowed`
- **Purpose:** Is Name Allowed through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/IsNameAllowed` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `name` | `string` | Display name. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## LoadAvatars

- **RPC:** `bale.users.v1.Users/LoadAvatars`
- **Purpose:** Load Avatars through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/LoadAvatars` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Uw)` | Target user, group, channel, or bot peer object. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## LoadBlockedUsers

- **RPC:** `bale.users.v1.Users/LoadBlockedUsers`
- **Purpose:** Load Blocked Users through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/LoadBlockedUsers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## LoadFullUsers

- **RPC:** `bale.users.v1.Users/LoadFullUsers`
- **Purpose:** Load Full Users through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/LoadFullUsers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userPeers` | `repeated message (Uw)` | user Peers. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## LoadFullUsersSequentially

- **RPC:** `bale.users.v1.Users/LoadFullUsersSequentially`
- **Purpose:** Load Full Users Sequentially through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/LoadFullUsersSequentially` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userPeers` | `repeated message (Uw)` | user Peers. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## LoadUsers

- **RPC:** `bale.users.v1.Users/LoadUsers`
- **Purpose:** Load Users through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/LoadUsers` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peers` | `repeated message (Uw)` | List of target peer objects. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## NotifyAboutDeviceInfo

- **RPC:** `bale.users.v1.Users/NotifyAboutDeviceInfo`
- **Purpose:** Notify About Device Info through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/NotifyAboutDeviceInfo` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `timeZone` | `optional wrapper (hU)` | time Zone. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## RemoveAvatar

- **RPC:** `bale.users.v1.Users/RemoveAvatar`
- **Purpose:** Remove Avatar through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/RemoveAvatar` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `avaterId` | `message (j1)` | avater Id. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## RemoveContact

- **RPC:** `bale.users.v1.Users/RemoveContact`
- **Purpose:** Remove Contact through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/RemoveContact` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `uid` | `int32` | Numeric user or peer identifier. |
| 2 | `accessHash` | `int64` | Server-issued access value for the associated object. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## RemoveDefaultCardNumber

- **RPC:** `bale.users.v1.Users/RemoveDefaultCardNumber`
- **Purpose:** Remove Default Card Number through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/RemoveDefaultCardNumber` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ResetContacts

- **RPC:** `bale.users.v1.Users/ResetContacts`
- **Purpose:** Reset Contacts through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/ResetContacts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SearchContacts

- **RPC:** `bale.users.v1.Users/SearchContacts`
- **Purpose:** Search Contacts through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/SearchContacts` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `request` | `string` | Request-specific query or payload. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SetUserPrivacyStatus

- **RPC:** `bale.users.v1.Users/SetUserPrivacyStatus`
- **Purpose:** Set User Privacy Status through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/SetUserPrivacyStatus` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `userId` | `int32` | Numeric user identifier. |
| 2 | `type` | `int32` | type. |
| 3 | `status` | `int32` | status. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## UnblockUser

- **RPC:** `bale.users.v1.Users/UnblockUser`
- **Purpose:** Unblock User through bale.users.v1.Users. Manages profiles, contacts, privacy, blocking, avatars, and user lookups.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.users.v1.Users/UnblockUser` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `peer` | `message (Uw)` | Target user, group, channel, or bot peer object. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
