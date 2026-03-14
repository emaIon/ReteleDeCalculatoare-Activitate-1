import socket

HOST = "127.0.0.1"
PORT = 5000


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))

        welcome = client_socket.recv(1024).decode()
        print(welcome)

        while True:
            command = input("Enter command: ").strip()
            if not command:
                print("Please type a command.")
                continue

            client_socket.sendall((command + "\n").encode())
            response = client_socket.recv(4096).decode().strip()
            print("Server response:", response)

            if command.upper() == "QUIT":
                break


if __name__ == "__main__":
    start_client()
