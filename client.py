import socket

SERVER_IP = "89.19.59.63"
SERVER_PORT = 51821

TIMEOUT = 3


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    client.settimeout(TIMEOUT)

    message = "HELLO MINIVPN"

    data = message.encode("utf-8")

    try:
        print(f"Sending: {message}")

        client.sendto(data, (SERVER_IP, SERVER_PORT))

        response, address = client.recvfrom(2048)

        print(f"Response from {address}:")
        print(response.decode("utf-8"))

    except TimeoutError:
        print("Error: server response timeout")

    finally:
        client.close()


if __name__ == "__main__":
    main()
