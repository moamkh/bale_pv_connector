# OGG/voice transcription

RPC: `bale.turing.v1.AI/GetTranscript`
Confirmed with Playwright in Bale Web 5.12.0 build 193962.

## How Bale Web uses it

For a voice message, the web client calls:

```javascript
GetTranscript({
  voice: documentMessage,
  outPeer: exPeer,
  messageId: { rid, date, seq },
})
```

The request references an **existing uploaded voice document**. Raw OGG bytes are not sent inside this RPC. Upload the voice first and retain its `fileId`, `accessHash`, size, filename, MIME type, peer, message identity, and complete document metadata.

Opus voice documents include an extension in field 7. Its nested audio metadata is in **field 3**, with duration in milliseconds in field 1. Preserve this extension and the empty caption field when present; omitting them causes `ErrInvalidArgument`. WAV inputs were also rejected with `ErrInvalidArgument` in live testing.

## Request schema

| # | Field | Type | Purpose |
|---:|---|---|---|
| 1 | `voice` | `DocumentMessage` | Existing OGG/voice document to transcribe |
| 2 | `outPeer` | `ExPeer` | Chat containing the voice message |
| 3 | `messageId` | `MessageId` | Original voice message identity |

`ExPeer` contains `type` (1), `id` (2), and `accessHash` (3). `MessageId` contains `date` (1), `rid` (2), and `seq` (3).

The captured voice used `application/ogg`; Bale voice messages commonly use `audio/ogg; codecs=opus`.

## Immediate response schema

| # | Field | Type | Purpose |
|---:|---|---|---|
| 1 | `mustWait` | optional `bool` | Whether the client must wait for an asynchronous result |
| 2 | `downloadSource` | optional message | Contains the transcript document when immediately available |

`downloadSource.documentMessage` is a `DocumentMessage` containing the transcript file, not necessarily plain text in the RPC body.

## Async result and errors

If `mustWait` is true, Bale Web listens for a `transcriptReady` update with:

| # | Field | Purpose |
|---:|---|---|
| 1 | `downloadSource` | Transcript document |
| 2 | `outPeer` | Original chat |
| 3 | `messageId` | Original voice message identity |
| 4 | `error` | Structured transcription error |

The web client waits up to 30 seconds for this update.

The captured five-second request returned `ErrInvalidArgument` with a Persian duration-validation message. Therefore this capture verifies the endpoint, request shape, and validation behavior—not a successful transcript. A successful result requires a voice message accepted by the server-side duration rules.

## Python client

```python
voice = DocumentMessage(
    file_id=file_id,
    access_hash=access_hash,
    file_size=file_size,
    name="voice.ogg",
    mime_type="audio/ogg; codecs=opus",
)
result = await client.get_transcript(
    voice,
    peer_id=chat_id,
    rid=message_rid,
    date=message_date,
    peer_type=1,
    access_hash=0,
)
```

`result["must_wait"]` indicates whether a separate `transcriptReady` update is required. `result["download_source"]` contains a parsed document when supplied immediately. Async `transcriptReady` update parsing still needs to be added separately.

Use `document_from_parsed(history_item["message"])` to rebuild the complete voice document with its duration extension instead of constructing a metadata-poor `DocumentMessage` manually.
