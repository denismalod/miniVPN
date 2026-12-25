import socket

from protocol import TYPE_ACK, TYPE_HELLO, decode_packet, encode_packet

HOST = "0.0.0.0"
PORT = 51821
BUFFER_SIZE = 2048


def main():

    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    server.bind((HOST, PORT))

    print(f"MiniVPN server listening on {PORT}/UDP")

    try:
        while True:

            data, address = server.recvfrom(BUFFER_SIZE)

            print(f"\nPacket received from {address}")

            try:
                packet = decode_packet(data)

            except ValueError as error:
                print(f"Invalid packet: {error}")
                continue

            print(f"Type:       {packet['type']}")
            print(f"Session:    {packet['session_id']}")
            print(f"Sequence:   {packet['sequence']}")
            print(f"Payload:    {packet['payload']!r}")

            if packet["type"] != TYPE_HELLO:
                print("Unexpected packet type")
                continue

            response_payload = b"HELLO ACCEPTED"

            response = encode_packet(
                packet_type=TYPE_ACK,
                session_id=packet["session_id"],
                sequence=packet["sequence"] + 1,
                payload=response_payload,
            )

            server.sendto(response, address)

            print("ACK sent")

    except KeyboardInterrupt:
        print("\nServer stopped")

    finally:
        server.close()


if __name__ == "__main__":
    main()
