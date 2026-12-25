import socket

HOST = "0.0.0.0"
PORT = 51821
BUFFER_SIZE = 2048


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    server.bind((HOST, PORT))

    print(f"MiniVPN server listening on {HOST}:{PORT}")

    try:
        while True:
            data, address = server.recvfrom(BUFFER_SIZE)

            message = data.decode("utf-8", errors="replace")

            print(f"Received from {address}: {message}")

            response = f"ACK: {message}".encode()

            server.sendto(response, address)

    except KeyboardInterrupt:
        print("\nServer stopped")

    finally:
        server.close()


if __name__ == "__main__":
    main()
