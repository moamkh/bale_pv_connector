"""Tests for auth protobuf builders and response parsing."""

import pytest

from bale_pv_connector.auth_messages import (
    AuthResult,
    StartPhoneAuthRequest,
    StartPhoneAuthResponse,
    ValidateCodeRequest,
)
from bale_pv_connector.protobuf_wire import ProtobufMessage, ProtobufParser


def test_start_phone_auth_request_serialization() -> None:
    req = StartPhoneAuthRequest(
        phone_number="989123456789",
        app_id=0,
        api_key="KEY",
        device_hash=b"\x00" * 32,
        device_title="test",
        preferred_languages=["fa"],
        send_code_type=0,
    )
    data = req.serialize()
    parsed = ProtobufParser(data).parse()
    assert parsed[1] == [989123456789]
    assert parsed[3] == [b"KEY"]
    assert parsed[5] == [b"test"]
    assert parsed[7] == [b"fa"]


def test_start_phone_auth_defaults_match_bale_web() -> None:
    req = StartPhoneAuthRequest(phone_number="989937856885")
    parsed = ProtobufParser(req.serialize()).parse()
    assert parsed[9] == [1]
    assert parsed[10] == [b"\x00\x01"]


@pytest.mark.asyncio
async def test_auth_client_generates_uuid_device_hash() -> None:
    from bale_pv_connector.auth_client import BaleAuthClient

    client = BaleAuthClient()
    try:
        device_hash = client._generate_device_hash("989937856885")
        assert len(device_hash) == 16
        assert client._generate_device_hash("989937856885") != device_hash
    finally:
        await client.close()


def test_validate_code_request_serialization() -> None:
    req = ValidateCodeRequest(
        transaction_hash="tx123",
        code="123456",
        is_jwt=True,
    )
    data = req.serialize()
    parsed = ProtobufParser(data).parse()
    assert parsed[1] == [b"tx123"]
    assert parsed[2] == [b"123456"]
    # is_jwt is wrapped in BoolValue { value: true }
    bool_wrapper = parsed[3][0]
    bool_parsed = ProtobufParser(bool_wrapper).parse()
    assert bool_parsed[1] == [1]


def test_start_phone_auth_response_parsing() -> None:
    msg = ProtobufMessage()
    msg.add_string(1, "transaction_hash_abc")
    msg.add_int32(2, 1)  # is_registered = true
    msg.add_int32(3, 2)  # activation_type
    msg.add_int32(5, 7)  # sent_code_type

    resp = StartPhoneAuthResponse(msg.serialize())
    assert resp.transaction_hash == "transaction_hash_abc"
    assert resp.is_registered is True
    assert resp.activation_type == 2
    assert resp.sent_code_type == 7


def test_start_phone_auth_response_distinguishes_absent_and_zero() -> None:
    absent = StartPhoneAuthResponse(b"")
    explicit_zero = StartPhoneAuthResponse(b"\x28\x00\x38\x00")

    assert absent.sent_code_type is None
    assert absent.next_send_code_type is None
    assert absent.code_expiration_date is None
    assert explicit_zero.sent_code_type == 0
    assert explicit_zero.next_send_code_type == 0


def test_start_phone_auth_response_parses_packed_and_unpacked_code_types() -> None:
    msg = ProtobufMessage()
    msg.add_packed_int32(11, [0, 7])
    msg.add_repeated_int32(11, [9])

    resp = StartPhoneAuthResponse(msg.serialize() + b"\x58\x00")

    assert resp.available_send_code_types == [0, 7, 9, 0]


def test_start_phone_auth_response_decodes_json_safe_int_wrappers() -> None:
    expiration = ProtobufMessage().add_int64(1, 123)
    timeout = ProtobufMessage().add_int32(1, 120)
    msg = ProtobufMessage().add_message(6, expiration)
    msg.add_message(8, ProtobufMessage(), include_empty=True)
    msg.add_message(9, timeout)

    resp = StartPhoneAuthResponse(msg.serialize())

    assert resp.code_expiration_date == {"value": 123}
    assert resp.next_send_code_wait_time == {"value": 0}
    assert resp.code_timeout == {"value": 120}


def test_start_phone_auth_response_reads_nested_ex_info_keys_without_decoding_values() -> None:
    ex_info = ProtobufMessage().add_int32(1, 10).serialize() + b"\x12\x01\xff"
    msg = ProtobufMessage().add_bytes(10, ex_info)

    resp = StartPhoneAuthResponse(msg.serialize())

    assert resp.ex_info_address_keys == [10]
    assert not hasattr(resp, "ex_info_address")


def test_auth_result_parsing() -> None:
    jwt_wrapper = ProtobufMessage().add_string(1, "my.jwt.token")
    msg = ProtobufMessage()
    msg.add_message(2, ProtobufMessage().add_int32(1, 42))  # user raw placeholder
    msg.add_message(4, jwt_wrapper)

    result = AuthResult(msg.serialize())
    assert result.jwt == "my.jwt.token"
    assert result.user_raw is not None
