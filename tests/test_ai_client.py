from unittest.mock import AsyncMock

import pytest

from bale_pv_connector.ai_client import (
    BaleAIClient,
    document_from_parsed,
    parse_transcript_response,
)
from bale_pv_connector.dialog_parser import parse_document_message
from bale_pv_connector.messaging_messages import AudioExt, DocumentMessage
from bale_pv_connector.protobuf_wire import ProtobufMessage, ProtobufParser


@pytest.mark.asyncio
async def test_get_transcript_serializes_voice_peer_and_message_id():
    ws = AsyncMock()
    ws.send_request.return_value = b""
    client = BaleAIClient(ws)
    voice = DocumentMessage(123, 456, 789, "voice.ogg", "audio/ogg; codecs=opus")
    await client.get_transcript(voice, 10, 20, 30, access_hash=40, seq=50)

    call = ws.send_request.await_args.kwargs
    assert call["service_name"] == "bale.turing.v1.AI"
    assert call["method"] == "GetTranscript"
    fields = ProtobufParser(call["payload"]).parse()
    document = ProtobufParser(fields[1][0]).parse()
    assert document[1] == [123]
    assert document[2] == [456]
    peer = ProtobufParser(fields[2][0]).parse()
    assert peer[2] == [10]
    assert peer[3] == [40]
    message_id = ProtobufParser(fields[3][0]).parse()
    assert message_id[1] == [30]
    assert message_id[2] == [20]
    assert message_id[3] == [50]


def test_parse_transcript_response_with_document():
    document = ProtobufMessage()
    document.add_int64(1, 123)
    document.add_int64(2, 456)
    source = ProtobufMessage()
    source.add_message(1, document)
    response = ProtobufMessage()
    response.add_message(2, source)
    result = parse_transcript_response(response.serialize())
    assert result["must_wait"] is False
    document = result["download_source"]["document_message"]
    assert document["file_id"] == 123
    assert document["access_hash"] == 456


def test_audio_duration_uses_document_extension_field_three():
    ext = ProtobufParser(AudioExt(3120).serialize()).parse()
    metadata = ProtobufParser(ext[3][0]).parse()
    assert metadata[1] == [3120]


def test_history_document_round_trip_preserves_transcription_metadata():
    parsed = parse_document_message(DocumentMessage(123, 456, 789, "voice.ogg", "audio/ogg", duration=3120).serialize())
    assert parsed["duration"] == 3120
    rebuilt = document_from_parsed(parsed)
    fields = ProtobufParser(rebuilt.serialize()).parse()
    assert fields[1] == [123]
    assert 7 in fields
    assert 8 in fields


def test_parse_transcript_must_wait():
    response = ProtobufMessage().add_bool(1, True)
    assert parse_transcript_response(response.serialize()) == {
        "must_wait": True,
        "download_source": None,
    }
