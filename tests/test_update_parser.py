"""Tests for WebSocket update parser."""

import json

import pytest

from bale_pv_connector.messaging_messages import Peer, TextMessage
from bale_pv_connector.protobuf_wire import ProtobufMessage
from bale_pv_connector.update_parser import BaleUpdateType, parse_ws_update, parse_ws_updates


def _build_text_message(text: str) -> bytes:
    msg = ProtobufMessage()
    msg.add_message(15, TextMessage(text))  # Message G -> textMessage
    return msg.serialize()


def _build_deleted_message() -> bytes:
    msg = ProtobufMessage()
    msg.add_message(
        3, ProtobufMessage(), include_empty=True
    )  # Message G -> empty deletedMessage marker
    return msg.serialize()


def _build_contact_message(payload: object) -> bytes:
    return ProtobufMessage().add_message(
        7, ProtobufMessage().add_string(1, json.dumps(payload))
    ).serialize()


def _build_media_batch_frame(*, peer_id: int, records: list[tuple[int, int, str]], group_id: int | None = None) -> bytes:
    """Build Web Bale field-52815 media batch with any number of photos."""
    batch = ProtobufMessage()
    batch.add_bytes(1, Peer(peer_id).serialize())
    for rid, file_id, filename in records:
        document = ProtobufMessage()
        document.add_int64(1, file_id)
        document.add_int64(2, peer_id)
        document.add_int32(3, 1024)
        document.add_string(4, filename)
        document.add_string(5, "image/jpeg")
        document.add_message(11, ProtobufMessage().add_int32(1, 1))
        if group_id is not None:
            document.add_message(12, ProtobufMessage().add_int64(1, group_id))

        content = ProtobufMessage().add_bytes(4, document.serialize())
        record = ProtobufMessage()
        record.add_int64(1, peer_id)
        record.add_int64(2, rid)
        record.add_int64(3, 1789890807814)
        record.add_bytes(4, content.serialize())
        batch.add_bytes(2, record.serialize())

    wrapper = ProtobufMessage().add_bytes(
        BaleUpdateType.MEDIA_BATCH, batch.serialize()
    )
    container = ProtobufMessage()
    container.add_bytes(1, wrapper.serialize())
    container.add_int64(4, 1789890807843)
    inner = ProtobufMessage().add_bytes(1, container.serialize())
    return ProtobufMessage().add_bytes(2, inner.serialize()).serialize()


def _build_update_message_frame(
    peer_id: int,
    sender_uid: int,
    rid: int,
    text: str,
) -> bytes:
    """Build a minimal WebSocket update frame for a new text message."""
    peer = Peer(peer_id).serialize()
    message = _build_text_message(text)

    update = ProtobufMessage()
    update.add_bytes(1, peer)
    update.add_int32(2, sender_uid)
    update.add_int64(4, rid)
    update.add_bytes(5, message)

    wrapper = ProtobufMessage()
    wrapper.add_bytes(BaleUpdateType.NEW_MESSAGE, update.serialize())

    inner = ProtobufMessage()
    inner.add_bytes(1, wrapper.serialize())

    outer = ProtobufMessage()
    outer.add_bytes(1, inner.serialize())

    return outer.serialize()


def _build_channel_message_frame(
    peer_id: int,
    message_id: int,
    text: str,
    peer_type: int = Peer.PEER_TYPE_USER,
    sender_info: bytes | None = None,
    edited: bool = False,
    channel_peer_id: int | None = None,
    channel_peer_type: int = Peer.PEER_TYPE_USER,
) -> bytes:
    """Build a WebSocket update frame for a channel/group/private edit message (field 162)."""
    peer = Peer(peer_id, peer_type).serialize()
    message = _build_text_message(text)

    channel_message = ProtobufMessage()
    channel_message.add_bytes(1, peer)
    channel_message.add_int64(2, message_id)
    channel_message.add_bytes(3, message)
    if sender_info is not None:
        channel_message.add_bytes(4, sender_info)
    # Real channel/group messages carry a varint date. Edited messages leave
    # field 5 unset (or send nested bytes), which the parser treats as the
    # edit marker together with the sender_info contents.
    if not edited:
        channel_message.add_int64(5, 1784128179040)
    if peer_type in (Peer.PEER_TYPE_GROUP, Peer.PEER_TYPE_CHANNEL):
        channel_message.add_bytes(9, peer)
    elif channel_peer_id is not None:
        # Private edits sometimes include a channel_peer referencing the self user.
        channel_message.add_bytes(9, Peer(channel_peer_id, channel_peer_type).serialize())

    wrapper = ProtobufMessage()
    wrapper.add_bytes(BaleUpdateType.CHANNEL_MESSAGE, channel_message.serialize())

    container = ProtobufMessage()
    container.add_bytes(1, wrapper.serialize())
    container.add_int64(4, 1784128179040)

    inner = ProtobufMessage()
    inner.add_bytes(1, container.serialize())

    outer = ProtobufMessage()
    outer.add_bytes(2, inner.serialize())

    return outer.serialize()


def test_parse_new_text_message_update() -> None:
    frame = _build_update_message_frame(peer_id=123, sender_uid=456, rid=789, text="hello")
    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["type"] == "message"
    assert parsed["sender_uid"] == 456
    assert parsed["rid"] == "789"
    assert parsed["peer"] == {"type": 1, "id": 123}
    assert parsed["text"] == "hello"
    assert parsed["message_type"] == "text"


def test_parse_web_bale_field_seven_quoted_reply() -> None:
    """A real reply wrapper has a nested RID, not a forwarded peer."""
    quoted_rid = 16089774319633367380
    reply_header = ProtobufMessage()
    reply_header.add_message(1, ProtobufMessage().add_int64(1, quoted_rid))
    reply_header.add_int64(3, 1755271951)
    reply_header.add_int64(4, 1790777608932)
    reply_header.add_bytes(5, _build_text_message("original"))
    reply_header.add_message(6, ProtobufMessage().add_int32(1, 1))

    update = ProtobufMessage()
    update.add_bytes(1, Peer(1755271951).serialize())
    update.add_int32(2, 1755271951)
    update.add_int64(4, 7782419478318198927)
    update.add_bytes(5, _build_text_message("gggg"))
    update.add_message(7, reply_header)
    wrapper = ProtobufMessage().add_bytes(BaleUpdateType.NEW_MESSAGE, update.serialize())
    inner = ProtobufMessage().add_bytes(1, wrapper.serialize())
    frame = ProtobufMessage().add_bytes(1, inner.serialize()).serialize()

    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["reply_to_msg_id"] == quoted_rid
    assert "forward_from" not in parsed


def test_parse_location_message_as_google_maps_link() -> None:
    # This is the protobuf shape observed for a real Bale attachment-menu
    # location share: Message G field 7 -> field 1 -> JSON app payload.
    payload = {
        "dataType": "location",
        "data": {"location": {"latitude": 35.721899889611116, "longitude": 51.33470010012388}},
    }
    message = ProtobufMessage().add_message(
        7, ProtobufMessage().add_string(1, json.dumps(payload))
    )
    update = ProtobufMessage()
    update.add_bytes(1, Peer(1755271951).serialize())
    update.add_int32(2, 1755271951)
    update.add_int64(4, 6744217007062444690)
    update.add_bytes(5, message.serialize())
    wrapper = ProtobufMessage().add_bytes(BaleUpdateType.NEW_MESSAGE, update.serialize())
    inner = ProtobufMessage().add_bytes(1, wrapper.serialize())
    frame = ProtobufMessage().add_bytes(1, inner.serialize()).serialize()

    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["rid"] == "6744217007062444690"
    assert parsed["message_type"] == "location"
    assert parsed["text"] == (
        "Location: https://www.google.com/maps/search/?api=1"
        "&query=35.721899889611116%2C51.33470010012388"
    )


@pytest.mark.parametrize("coordinates", [
    {"latitude": 91, "longitude": 0},
    {"latitude": "35.7", "longitude": 51.3},
    {"latitude": True, "longitude": 51.3},
])
def test_invalid_location_does_not_create_map_link(coordinates: dict) -> None:
    from bale_pv_connector.update_parser import _parse_message_content

    payload = {"dataType": "location", "data": {"location": coordinates}}
    message = ProtobufMessage().add_message(
        7, ProtobufMessage().add_string(1, json.dumps(payload))
    )
    parsed = _parse_message_content(message.serialize())
    assert parsed is not None
    assert parsed["message_type"] == "unsupported"


def test_parse_shared_contact_card_with_multiple_deduplicated_values() -> None:
    payload = {
        "dataType": "contact",
        "data": {
            "contact": {
                "name": "  Sara Shared  ",
                "phones": [" +989120000000 ", "+989120000000", "+989350000000"],
                "emails": ["sara@example.com", "sara@example.com", "work@example.com"],
            }
        },
    }
    update = ProtobufMessage()
    update.add_bytes(1, Peer(1755271951).serialize())
    update.add_int32(2, 42)
    update.add_int64(4, 6744217007062444691)
    update.add_bytes(5, _build_contact_message(payload))
    wrapper = ProtobufMessage().add_bytes(BaleUpdateType.NEW_MESSAGE, update.serialize())
    inner = ProtobufMessage().add_bytes(1, wrapper.serialize())
    frame = ProtobufMessage().add_bytes(1, inner.serialize()).serialize()

    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["message_type"] == "contact"
    assert parsed["text"] == (
        "Contact: Sara Shared\n"
        "Phones: +989120000000, +989350000000\n"
        "Emails: sara@example.com, work@example.com"
    )
    assert parsed["sender_uid"] == 42
    assert "contact" not in parsed


@pytest.mark.parametrize("payload", [
    {"dataType": "sender", "data": {"contact": {"name": "Wrong", "phones": [], "emails": []}}},
    {"dataType": "contact", "data": {"contact": {"name": 42, "phones": [], "emails": []}}},
    {"dataType": "contact", "data": {"contact": {"name": "Sara", "phones": [42], "emails": []}}},
    {"dataType": "contact", "data": {"contact": {"name": "Sara", "phones": [], "emails": {}}}},
    {"dataType": "contact", "data": {"contact": {"name": "", "phones": [], "emails": []}}},
    {"dataType": "contact", "data": {"contact": None}},
])
def test_invalid_shared_contact_is_safe_service_notice(payload: dict) -> None:
    from bale_pv_connector.update_parser import _parse_message_content

    parsed = _parse_message_content(_build_contact_message(payload))
    assert parsed == {"text": "", "message_type": "unsupported"}


def test_malformed_shared_contact_json_is_safe_service_notice() -> None:
    from bale_pv_connector.update_parser import _parse_message_content

    message = ProtobufMessage().add_message(
        7, ProtobufMessage().add_bytes(1, b"\xffnot-json")
    )
    parsed = _parse_message_content(message.serialize())
    assert parsed == {"text": "", "message_type": "unsupported"}


def test_parse_deleted_message_update() -> None:
    peer = Peer(123).serialize()
    update = ProtobufMessage()
    update.add_bytes(1, peer)
    update.add_int32(2, 456)
    update.add_int64(4, 789)
    update.add_bytes(5, _build_deleted_message())
    wrapper = ProtobufMessage().add_bytes(
        BaleUpdateType.NEW_MESSAGE, update.serialize()
    )
    inner = ProtobufMessage().add_bytes(1, wrapper.serialize())
    frame = ProtobufMessage().add_bytes(1, inner.serialize()).serialize()

    parsed = parse_ws_update(frame)

    assert parsed is not None
    assert parsed["rid"] == "789"
    assert parsed["deleted"] is True
    assert parsed["message_type"] == "deleted"
    assert parsed["text"] == ""


def test_parse_web_bale_dedicated_delete_update() -> None:
    """Parse the field-54341 delete frame captured from production Web Bale."""
    reference = ProtobufMessage()
    reference.add_int64(1, 1789547704022)
    reference.add_int64(2, 9407350905859307013)

    deleted = ProtobufMessage()
    deleted.add_bytes(1, reference.serialize())
    deleted.add_bytes(2, Peer(1755271951).serialize())

    wrapper = ProtobufMessage().add_bytes(
        BaleUpdateType.DELETE_MESSAGE, deleted.serialize()
    )
    container = ProtobufMessage()
    container.add_bytes(1, wrapper.serialize())
    container.add_int64(3, 42895)
    container.add_int64(4, 1789547751768)
    inner = ProtobufMessage().add_bytes(1, container.serialize())
    frame = ProtobufMessage().add_bytes(2, inner.serialize()).serialize()

    parsed = parse_ws_update(frame)

    assert parsed == {
        "type": "message",
        "rid": "9407350905859307013",
        "date": 1789547704022,
        "peer": {"type": 1, "id": 1755271951},
        "text": "",
        "message_type": "deleted",
        "deleted": True,
    }


def test_parse_web_bale_media_batch_fans_out_every_photo() -> None:
    frame = _build_media_batch_frame(
        peer_id=1694458917,
        records=[
            (1125873486199994588, 15061249203552001792, "first.jpg"),
            (14764327620305682142, 4766472998868819712, "second.jpg"),
            (10963754209466357096, 4645629018665590531, "third.jpg"),
            (918273645546372819, 4645629018665590532, "fourth.jpg"),
        ],
    )

    # Single-event compatibility API identifies the frame; the fan-out API
    # returns each original Bale media message separately.
    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["type"] == "media_batch"

    events = parse_ws_updates(frame)
    assert [event["rid"] for event in events] == [
        "1125873486199994588",
        "14764327620305682142",
        "10963754209466357096",
        "918273645546372819",
    ]
    assert all(event["peer"] == {"type": 1, "id": 1694458917} for event in events)
    assert {event["media_group_id"] for event in events} == {"1125873486199994588"}
    assert [event["media_group_index"] for event in events] == [0, 1, 2, 3]
    assert [event["media"]["file_name"] for event in events] == [
        "first.jpg",
        "second.jpg",
        "third.jpg",
        "fourth.jpg",
    ]


def test_native_bale_album_keeps_its_anchor_before_equal_time_members() -> None:
    frame = _build_media_batch_frame(peer_id=7, group_id=91,
                                    records=[(83, 4, 'second.jpg'), (91, 3, 'caption.jpg')])
    items = parse_ws_updates(frame)
    assert [(item['rid'], item['media_group_id'], item['media_group_index']) for item in items] == [
        ('91', '91', 0), ('83', '91', 1),
    ]


def test_parse_channel_message_update() -> None:
    """Real channel/group messages carry senderInfo with the actual sender uid."""
    sender_info = ProtobufMessage()
    sender_info.add_int64(1, 987654321)
    frame = _build_channel_message_frame(
        peer_id=1678156035,
        message_id=9163593588334364845,
        text="group hello",
        peer_type=Peer.PEER_TYPE_GROUP,
        sender_info=sender_info.serialize(),
    )
    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["type"] == "channel_message"
    assert parsed["sender_uid"] == 987654321
    assert parsed["message_id"] == "9163593588334364845"
    assert parsed["peer"] == {"type": 2, "id": 1678156035}
    assert parsed["text"] == "group hello"
    assert parsed.get("edited") is not True


def test_parse_channel_message_edit_update() -> None:
    """Edited group/channel messages carry the original date in senderInfo."""
    sender_info = ProtobufMessage()
    sender_info.add_int64(1, 1784128171355)
    frame = _build_channel_message_frame(
        peer_id=1678156035,
        message_id=9163593588334364845,
        text="mew mew",
        peer_type=Peer.PEER_TYPE_GROUP,
        sender_info=sender_info.serialize(),
        edited=True,
    )
    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["type"] == "channel_message"
    assert parsed["sender_uid"] == 1678156035
    assert parsed["message_id"] == "9163593588334364845"
    assert parsed["peer"] == {"type": 2, "id": 1678156035}
    assert parsed["text"] == "mew mew"
    assert parsed.get("edited") is True
    assert parsed.get("original_date") == 1784128171355


def test_parse_private_edit_ignores_channel_peer_self() -> None:
    """Edited private messages must use field-1 peer, not channel_peer (self)."""
    sender_info = ProtobufMessage()
    sender_info.add_int64(1, 1784130143424)
    frame = _build_channel_message_frame(
        peer_id=1755271951,
        message_id=6753639098130093411,
        text="tessssstttttttt edited",
        peer_type=Peer.PEER_TYPE_USER,
        sender_info=sender_info.serialize(),
        edited=True,
        channel_peer_id=1654537797,  # self user id, must not become chat_id/sender
    )
    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["type"] == "channel_message"
    # sender_uid must be the chat partner from field 1, not the self id from channel_peer
    assert parsed["sender_uid"] == 1755271951
    assert parsed["message_id"] == "6753639098130093411"
    assert parsed["peer"] == {"type": 1, "id": 1755271951}
    assert parsed["text"] == "tessssstttttttt edited"
    assert parsed.get("edited") is True


def test_parse_unknown_update_returns_none() -> None:
    frame = ProtobufMessage().add_bytes(1, b"not a valid update").serialize()
    assert parse_ws_update(frame) is None


def _build_service_message_frame(peer_id: int, sender_uid: int, rid: int) -> bytes:
    """Frame whose Message G carries only an unknown content field.

    Simulates Bale's ServiceMessage bodies (e.g. the "<name> joined Bale"
    contact-registered notice) which contain no text/document/sticker fields.
    """
    service_body = ProtobufMessage()
    service_body.add_int64(1, sender_uid)  # opaque service payload
    msg = ProtobufMessage()
    msg.add_bytes(2, service_body.serialize())  # unknown content field in Message G

    update = ProtobufMessage()
    update.add_bytes(1, Peer(peer_id).serialize())
    update.add_int32(2, sender_uid)
    update.add_int64(4, rid)
    update.add_bytes(5, msg.serialize())

    wrapper = ProtobufMessage()
    wrapper.add_bytes(BaleUpdateType.NEW_MESSAGE, update.serialize())

    inner = ProtobufMessage()
    inner.add_bytes(1, wrapper.serialize())

    outer = ProtobufMessage()
    outer.add_bytes(1, inner.serialize())

    return outer.serialize()


@pytest.mark.parametrize("field", [16, 29, 777])
def test_unrecognized_customer_content_is_not_a_service_notice(field):
    from bale_pv_connector.update_parser import _parse_message_content

    body = ProtobufMessage().add_bytes(field, b"opaque customer content")
    assert _parse_message_content(body.serialize()) == {"message_type": "unsupported", "text": ""}


@pytest.mark.parametrize("field", [5, 11])
def test_service_and_empty_envelopes_are_silent(field):
    from bale_pv_connector.update_parser import _parse_message_content

    body = ProtobufMessage().add_message(field, ProtobufMessage(), include_empty=True)
    assert _parse_message_content(body.serialize())["message_type"] == "service"


@pytest.mark.parametrize("field", [12, 24])
def test_sticker_variants_remain_media(field):
    from bale_pv_connector.update_parser import _parse_message_content

    ref = ProtobufMessage().add_int64(1, 123).add_int64(2, 456)
    variant = ProtobufMessage().add_message(1, ref)
    sticker = ProtobufMessage().add_message(3, variant)
    body = ProtobufMessage().add_message(field, sticker)
    assert _parse_message_content(body.serialize())["media"]["file_id"] == "123"


def test_parse_service_message_update_is_tagged_service() -> None:
    """A message with no displayable content must be tagged, not dropped."""
    frame = _build_service_message_frame(peer_id=456, sender_uid=456, rid=999)
    parsed = parse_ws_update(frame)
    assert parsed is not None
    assert parsed["type"] == "message"
    assert parsed["sender_uid"] == 456
    assert parsed["text"] == ""
    assert parsed["message_type"] == "service"
    assert parsed.get("media") is None
