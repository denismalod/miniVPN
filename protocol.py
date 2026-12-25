import struct

# Protocol identification
MAGIC = b"MVPN"

# Protocol version
VERSION = 1

# Packet types
TYPE_HELLO = 1
TYPE_ACK = 2

# Header format
HEADER_FORMAT = "!4sBBQIH"

HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

# Maximum payload size for our application
MAX_PAYLOAD_SIZE = 1400


def encode_packet(
    packet_type: int, session_id: int, sequence: int, payload: bytes
) -> bytes:

    if not isinstance(payload, bytes):
        raise TypeError("Payload must be bytes")

    if len(payload) > MAX_PAYLOAD_SIZE:
        raise ValueError("Payload is too large")

    header = struct.pack(
        HEADER_FORMAT, MAGIC, VERSION, packet_type, session_id, sequence, len(payload)
    )

    return header + payload


def decode_packet(data: bytes) -> dict:

    if len(data) < HEADER_SIZE:
        raise ValueError("Packet is too short")

    magic, version, packet_type, session_id, sequence, payload_length = struct.unpack(
        HEADER_FORMAT, data[:HEADER_SIZE]
    )

    if magic != MAGIC:
        raise ValueError("Invalid protocol identifier")

    if version != VERSION:
        raise ValueError("Unsupported protocol version")

    if payload_length > MAX_PAYLOAD_SIZE:
        raise ValueError("Payload is too large")

    if len(data) != HEADER_SIZE + payload_length:
        raise ValueError("Invalid payload length")

    payload = data[HEADER_SIZE:]

    return {
        "type": packet_type,
        "session_id": session_id,
        "sequence": sequence,
        "payload": payload,
    }
