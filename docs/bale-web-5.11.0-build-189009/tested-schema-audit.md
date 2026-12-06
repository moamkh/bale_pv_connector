# Schema audit for live-tested endpoints

This audit distinguishes **top-level RPC fields** from **fully resolved nested request/response schemas**.

Current status for the 26 endpoints exercised through the Python client or confirmed through Playwright:

- Top-level request schemas: available for all 26.
- Top-level response schemas: available for all 26, including common empty responses.
- Fully resolved nested request and response graphs: **not yet complete for all 26**.
- `LoadHistory` now has a dedicated corrected schema and live evidence in `load-history-schema.md`.

The earlier `priority-schemas.json` extraction preserves minified aliases, but aliases reused in different webpack modules were not always resolved to the correct module. It must therefore be treated as a research index, not a generated official `.proto` contract. Dedicated live-confirmed documents take precedence.

## Endpoints audited

- `bale.auth.v1.Auth/StartPhoneAuth`
- `bale.auth.v1.Auth/ValidateCode`
- `bale.messaging.v2.Messaging/LoadDialogs`
- `bale.messaging.v2.Messaging/LoadHistory`
- `bale.users.v1.Users/GetContacts`
- `bale.users.v1.Users/SearchContacts`
- `bale.users.v1.Users/GetFullUser`
- `bale.users.v1.Users/LoadUsers`
- `bale.users.v1.Users/ImportContacts`
- `bale.groups.v1.Groups/LoadGroups`
- `bale.groups.v1.Groups/GetFullGroup`
- `bale.presence.v1.Presence/SetOnline`
- `bale.presence.v1.Presence/SubscribeToOnline`
- `bale.presence.v1.Presence/SubscribeFromOnline`
- `bale.presence.v1.Presence/Typing`
- `bale.presence.v1.Presence/StopTyping`
- `bale.messaging.v2.Messaging/SendMessage`
- `bale.messaging.v2.Messaging/UpdateMessage`
- `bale.messaging.v2.Messaging/DeleteMessage`
- `bale.messaging.v2.Messaging/MessageRead`
- `bale.abacus.v1.Abacus/MessageSetReaction`
- `bale.abacus.v1.Abacus/MessageRemoveReaction`
- `bale.abacus.v1.Abacus/GetMessageReactionsList`
- `ai.bale.server.Files/GetNasimFileUrl`
- `ai.bale.server.Files/GetNasimFileUrls`
- `ai.bale.server.Files/GetNasimFileUploadUrl`

Successful live calls confirm that the request paths used by those tests work. They do not prove that every optional nested field or every response variant has been implemented.
