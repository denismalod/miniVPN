import secrets
import socket

from protocol import TYPE_ACK, TYPE_HELLO, decode_packet, encode_packet

SERVER_IP = "89.19.59.63"
SERVER_PORT = 51821

TIMEOUT = 3


def main():

    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    client.settimeout(TIMEOUT)

    # Generate a random session identifier
    session_id = secrets.randbits(64)

    sequence = 1

    payload = b"HELLO MINIVPN"

    packet = encode_packet(
        packet_type=TYPE_HELLO,
        session_id=session_id,
        sequence=sequence,
        payload=payload,
    )

    try:

        print("Sending MiniVPN packet...")
        print(f"Session ID: {session_id}")
        print("Raw packet:")
        print(packet.hex(" "))

        client.sendto(packet, (SERVER_IP, SERVER_PORT))

        response, address = client.recvfrom(2048)

        print(f"\nResponse from {address}")

        decoded = decode_packet(response)

        if decoded["type"] != TYPE_ACK:
            print("Unexpected response type")
            return

        if decoded["session_id"] != session_id:
            print("Session ID mismatch")
            return

        if decoded["sequence"] != sequence + 1:
            print("Unexpected sequence number")
            return

        print(f"Type:     {decoded['type']}")
        print(f"Sequence: {decoded['sequence']}")
        print(f"Payload:  {decoded['payload'].decode('utf-8')}")

    except TimeoutError:
        print("Server response timeout")

    finally:
        client.close()


if __name__ == "__main__":
    main()
