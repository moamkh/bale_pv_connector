# Bale Web 5.11.0 API documentation

Target: **web.bale.ai 5.11.0, build 189009**.
Client assessed: **bale_pv_connector 0.3.0**.

> Unofficial private RPC API. This is not Bale's public Bot API. Authentication, feature flags, and server authorization still apply.

## Files

- [Client coverage report](coverage-report.md): implementation quality, defects, and priorities.
- [Machine-readable coverage](coverage.json): status for every RPC.
- [Extracted API reference](api-reference.json): 619 RPCs with parameters, types, usage, and evidence.
- [All endpoints table](all-endpoints.md): quick-search catalog.
- [Priority nested schemas](priority-schemas.md): chat, media, groups/channels, contacts, presence, and reactions.
- [Machine-readable priority schemas](priority-schemas.json): recursively resolved nested messages.
- [Live schema evidence](priority-live-evidence.md): Playwright-confirmed contact, text, and media flows.
- [LoadHistory schema and web usage](load-history-schema.md): corrected request, response, and nested message details.
- [Tested schema audit](tested-schema-audit.md): current completeness and alias-resolution limitations.

## Services

| Service | RPCs | Documentation |
|---|---:|---|
| `ai.bale.pushak.Push` | 5 | [Open](services/ai-bale-pushak-Push.md) |
| `ai.bale.server.Files` | 8 | [Open](services/ai-bale-server-Files.md) |
| `bale.abacus.v1.Abacus` | 9 | [Open](services/bale-abacus-v1-Abacus.md) |
| `bale.advertisement.v1.Advertisement` | 123 | [Open](services/bale-advertisement-v1-Advertisement.md) |
| `bale.appzar.v1.Appzar` | 3 | [Open](services/bale-appzar-v1-Appzar.md) |
| `bale.auth.v1.Auth` | 25 | [Open](services/bale-auth-v1-Auth.md) |
| `bale.balebank.v1.GoldGiftPacket` | 3 | [Open](services/bale-balebank-v1-GoldGiftPacket.md) |
| `bale.balebank.v1.GoldWallet` | 2 | [Open](services/bale-balebank-v1-GoldWallet.md) |
| `bale.bank.v1.Bank` | 16 | [Open](services/bale-bank-v1-Bank.md) |
| `bale.charnet.v1.CharnetService` | 10 | [Open](services/bale-charnet-v1-CharnetService.md) |
| `bale.crowdfunding.v1.CrowdFunding` | 2 | [Open](services/bale-crowdfunding-v1-CrowdFunding.md) |
| `bale.fanoos.v1.fanoos` | 2 | [Open](services/bale-fanoos-v1-fanoos.md) |
| `bale.garson.v1.Garson` | 12 | [Open](services/bale-garson-v1-Garson.md) |
| `bale.ghasedak.v1.GhasedakService` | 2 | [Open](services/bale-ghasedak-v1-GhasedakService.md) |
| `bale.giftpacket.v1.GiftPacket` | 2 | [Open](services/bale-giftpacket-v1-GiftPacket.md) |
| `bale.groups.v1.Groups` | 54 | [Open](services/bale-groups-v1-Groups.md) |
| `bale.ketf.v1.Ketf` | 13 | [Open](services/bale-ketf-v1-Ketf.md) |
| `bale.kifpool.v1.Kifpool` | 29 | [Open](services/bale-kifpool-v1-Kifpool.md) |
| `bale.magazine.v1.Magazine` | 8 | [Open](services/bale-magazine-v1-Magazine.md) |
| `bale.market.v1.Market` | 26 | [Open](services/bale-market-v1-Market.md) |
| `bale.maviz.v1.MavizStream` | 4 | [Open](services/bale-maviz-v1-MavizStream.md) |
| `bale.meet.v1.Meet` | 30 | [Open](services/bale-meet-v1-Meet.md) |
| `bale.message_stream.v1.MessageStream` | 2 | [Open](services/bale-message_stream-v1-MessageStream.md) |
| `bale.messaging.v2.Messaging` | 46 | [Open](services/bale-messaging-v2-Messaging.md) |
| `bale.microbanki.v1.MicroBanki` | 3 | [Open](services/bale-microbanki-v1-MicroBanki.md) |
| `bale.organizations.v1.Organizations` | 2 | [Open](services/bale-organizations-v1-Organizations.md) |
| `bale.pfm.v1.Pfm` | 14 | [Open](services/bale-pfm-v1-Pfm.md) |
| `bale.pishvaz.v1.Pishvaz` | 3 | [Open](services/bale-pishvaz-v1-Pishvaz.md) |
| `bale.poll.v1.Poll` | 5 | [Open](services/bale-poll-v1-Poll.md) |
| `bale.presence.v1.Presence` | 11 | [Open](services/bale-presence-v1-Presence.md) |
| `bale.ramz.v1.Ramz` | 6 | [Open](services/bale-ramz-v1-Ramz.md) |
| `bale.recommender.v1.Recommender` | 4 | [Open](services/bale-recommender-v1-Recommender.md) |
| `bale.report.v1.Report` | 2 | [Open](services/bale-report-v1-Report.md) |
| `bale.sap.v1.Sap` | 15 | [Open](services/bale-sap-v1-Sap.md) |
| `bale.schedule.v1.Scheduler` | 6 | [Open](services/bale-schedule-v1-Scheduler.md) |
| `bale.search.v1.Search` | 14 | [Open](services/bale-search-v1-Search.md) |
| `bale.shared_media.v1.SharedMediaService` | 2 | [Open](services/bale-shared_media-v1-SharedMediaService.md) |
| `bale.story.v1.Story` | 23 | [Open](services/bale-story-v1-Story.md) |
| `bale.timche.v1.Timche` | 5 | [Open](services/bale-timche-v1-Timche.md) |
| `bale.tldr.v1.TLDR` | 2 | [Open](services/bale-tldr-v1-TLDR.md) |
| `bale.top_peer.v1.TopPeer` | 2 | [Open](services/bale-top_peer-v1-TopPeer.md) |
| `bale.turing.v1.AI` | 2 | [Open](services/bale-turing-v1-AI.md) |
| `bale.users.v1.Users` | 36 | [Open](services/bale-users-v1-Users.md) |
| `bale.v1.Configs` | 3 | [Open](services/bale-v1-Configs.md) |
| `bale.v1.Images` | 11 | [Open](services/bale-v1-Images.md) |
| `bale.wallet.v1.Wallet` | 12 | [Open](services/bale-wallet-v1-Wallet.md) |

## Interpretation

- **Implemented:** compatible executable request path found statically.
- **Partial:** path exists but schema, wrapper, or response handling is incomplete.
- **Incorrect:** executable path conflicts with the extracted service or schema.
- **Missing:** no executable path; stubs and serializer-only classes are not counted.
- Unit test success does not establish live server compatibility.