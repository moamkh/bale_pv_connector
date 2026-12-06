# bale.auth.v1.Auth

Bale Web 5.11.0 build 189009 — 25 RPCs.

Statuses refer to `bale_pv_connector` 0.3.0. **Implemented** means a typed request path was found statically. Every RPC is also available through raw `call_rpc` transport; neither claim proves live conformance.

## ChangeLanguage

- **RPC:** `bale.auth.v1.Auth/ChangeLanguage`
- **Purpose:** Change Language through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/ChangeLanguage` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

**How and why:** Stores the account language preference so the service and clients use the selected language.

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `language` | `int32` | BCP-style client language code, for example fa or en. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ChangePhone

- **RPC:** `bale.auth.v1.Auth/ChangePhone`
- **Purpose:** Change Phone through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/ChangePhone` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `phoneNumber` | `int64` | Phone number in international numeric form, including country code. |
| 2 | `code` | `string` | code. |
| 3 | `transactionHash` | `string` | transaction Hash. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## DeleteAccount

- **RPC:** `bale.auth.v1.Auth/DeleteAccount`
- **Purpose:** Delete Account through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/DeleteAccount` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `code` | `string` | code. |
| 2 | `transactionHash` | `string` | transaction Hash. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## EnableTwoFactorAuthentication

- **RPC:** `bale.auth.v1.Auth/EnableTwoFactorAuthentication`
- **Purpose:** Enable Two Factor Authentication through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/EnableTwoFactorAuthentication` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `email` | `string` | email. |
| 2 | `password` | `string` | password. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetAuthSessions

- **RPC:** `bale.auth.v1.Auth/GetAuthSessions`
- **Purpose:** Get Auth Sessions through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/GetAuthSessions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetBajeBamTicket

- **RPC:** `bale.auth.v1.Auth/GetBajeBamTicket`
- **Purpose:** Get Baje Bam Ticket through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/GetBajeBamTicket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `expDateTime` | `int64` | exp Date Time. |
| 2 | `mobileNo` | `string` | mobile No. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetBaleTicket

- **RPC:** `bale.auth.v1.Auth/GetBaleTicket`
- **Purpose:** Get Bale Ticket through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/GetBaleTicket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `expDateTime` | `int64` | exp Date Time. |
| 2 | `mobileNo` | `string` | mobile No. |
| 3 | `clientId` | `string` | client Id. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetJWTToken

- **RPC:** `bale.auth.v1.Auth/GetJWTToken`
- **Purpose:** Get JWT Token through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/GetJWTToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetTicket

- **RPC:** `bale.auth.v1.Auth/GetTicket`
- **Purpose:** Get Ticket through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/GetTicket` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `jsonRequest` | `string` | json Request. |
| 2 | `jsonSign` | `string` | json Sign. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## GetUserIdToken

- **RPC:** `bale.auth.v1.Auth/GetUserIdToken`
- **Purpose:** Get User Id Token through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/GetUserIdToken` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `ticket` | `string` | ticket. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## IsTwoFactorAuthenticationEnabled

- **RPC:** `bale.auth.v1.Auth/IsTwoFactorAuthenticationEnabled`
- **Purpose:** Is Two Factor Authentication Enabled through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/IsTwoFactorAuthenticationEnabled` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## RecoverPassword

- **RPC:** `bale.auth.v1.Auth/RecoverPassword`
- **Purpose:** Recover Password through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/RecoverPassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 2 | `transactionHash` | `string` | transaction Hash. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SendChangePhoneVerificationCode

- **RPC:** `bale.auth.v1.Auth/SendChangePhoneVerificationCode`
- **Purpose:** Send Change Phone Verification Code through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/SendChangePhoneVerificationCode` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SendDeleteAccountVerificationCode

- **RPC:** `bale.auth.v1.Auth/SendDeleteAccountVerificationCode`
- **Purpose:** Send Delete Account Verification Code through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/SendDeleteAccountVerificationCode` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SetNewPassword

- **RPC:** `bale.auth.v1.Auth/SetNewPassword`
- **Purpose:** Set New Password through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/SetNewPassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `newPassword` | `string` | new Password. |
| 2 | `transactionHash` | `string` | transaction Hash. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SignOut

- **RPC:** `bale.auth.v1.Auth/SignOut`
- **Purpose:** Sign Out through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/SignOut` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## SignUp

- **RPC:** `bale.auth.v1.Auth/SignUp`
- **Purpose:** Sign Up through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/SignUp` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionHash` | `string` | transaction Hash. |
| 2 | `name` | `string` | Display name. |
| 3 | `sex` | `int32` | sex. |
| 4 | `password` | `optional wrapper (hU)` | password. |
| 5 | `language` | `int32` | BCP-style client language code, for example fa or en. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## StartPhoneAuth

- **RPC:** `bale.auth.v1.Auth/StartPhoneAuth`
- **Purpose:** Start Phone Auth through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/StartPhoneAuth` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

**How and why:** Starts phone authentication and returns a transaction hash used by ValidateCode.

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `phoneNumber` | `int64` | Phone number in international numeric form, including country code. |
| 2 | `appId` | `int32` | app Id. |
| 3 | `apiKey` | `string` | api Key. |
| 4 | `deviceHash` | `bytes` | device Hash. |
| 5 | `deviceTitle` | `string` | device Title. |
| 6 | `timeZone` | `optional wrapper (hU)` | time Zone. |
| 7 | `preferredLanguages` | `repeated string` | preferred Languages. |
| 8 | `imeiList` | `message (Ye)` | imei List. |
| 9 | `sendCodeType` | `int32` | send Code Type. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## TerminateAllSessions

- **RPC:** `bale.auth.v1.Auth/TerminateAllSessions`
- **Purpose:** Terminate All Sessions through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/TerminateAllSessions` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `empty_request_confirmed`

No parameters were recovered. Check `parameter_extraction`: this may be a confirmed empty request or an unresolved schema.

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## TerminateSession

- **RPC:** `bale.auth.v1.Auth/TerminateSession`
- **Purpose:** Terminate Session through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/TerminateSession` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `id` | `int32` | id. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ValidateCode

- **RPC:** `bale.auth.v1.Auth/ValidateCode`
- **Purpose:** Validate Code through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **implemented**
- **Client assessment:** Typed async request builder and service-client path implemented. Static schema comparison only; live conformance is not implied.
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/ValidateCode` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

**How and why:** Validates the code for the transaction started by StartPhoneAuth and establishes the authenticated session.

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionHash` | `string` | transaction Hash. |
| 2 | `code` | `string` | code. |
| 3 | `isJwt` | `optional wrapper (_t)` | is Jwt. |
| 4 | `futureAuthTokens` | `repeated string` | future Auth Tokens. |
| 5 | `language` | `int32` | BCP-style client language code, for example fa or en. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## ValidatePassword

- **RPC:** `bale.auth.v1.Auth/ValidatePassword`
- **Purpose:** Validate Password through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/ValidatePassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `transactionHash` | `string` | transaction Hash. |
| 2 | `password` | `string` | password. |
| 3 | `isJwt` | `optional wrapper (_t)` | is Jwt. |
| 4 | `language` | `int32` | BCP-style client language code, for example fa or en. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## VerifyEmail

- **RPC:** `bale.auth.v1.Auth/VerifyEmail`
- **Purpose:** Verify Email through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/VerifyEmail` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `email` | `string` | email. |
| 2 | `code` | `string` | code. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## VerifyPassword

- **RPC:** `bale.auth.v1.Auth/VerifyPassword`
- **Purpose:** Verify Password through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/VerifyPassword` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `password` | `string` | password. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.

## VerifyPasswordRecovery

- **RPC:** `bale.auth.v1.Auth/VerifyPasswordRecovery`
- **Purpose:** Verify Password Recovery through bale.auth.v1.Auth. Authenticates users and manages sessions, language, devices, and account credentials.
- **Client status:** **missing**
- **Client assessment:** No endpoint-specific typed builder. Raw transport is available through BaleClient.call_rpc(service, method, serialized_payload).
- **Transport:** protobuf unary RPC over authenticated WebSocket; unary HTTP POST may also be supported
- **WebSocket:** `wss://next-ws.bale.ai/ws/`
- **HTTP path template:** `POST /bale.auth.v1.Auth/VerifyPasswordRecovery` (not individually verified except where noted)
- **Streaming:** request=false, response=false
- **Schema extraction:** `fields_recovered`

| # | Parameter | Protobuf type | Purpose |
|---:|---|---|---|
| 1 | `code` | `string` | code. |
| 2 | `transactionHash` | `string` | transaction Hash. |

**Evidence:** `index.3c7aa52c16.js` — client protobuf descriptor and request encoder.
