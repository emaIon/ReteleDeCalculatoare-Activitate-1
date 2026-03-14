import socket
import threading

from protocol import process_command
from store import ProductStore

HOST = "127.0.0.1"
PORT = 5000

store = ProductStore()


def handle_client(conn: socket.socket, addr):
    print(f"[CONNECTED] {addr}")
    with conn:
        conn.sendall(
            (
                "Connected to product server.\n"
                "Available commands: ADD, GET, REMOVE, LIST, COUNT, CLEAR, UPDATE, POP, QUIT\n"
            ).encode()
        )

        buffer = ""
        while True:
            data = conn.recv(1024)
            if not data:
                break

            buffer += data.decode()

            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                response, should_close = process_command(line, store)
                conn.sendall((response + "\n").encode())

                if should_close:
                    print(f"[DISCONNECTED] {addr}")
                    return

    print(f"[DISCONNECTED] {addr}")


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f"Server started on {HOST}:{PORT}")

        while True:
            conn, addr = server_socket.accept()
            client_thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            client_thread.start()


if __name__ == "__main__":
    start_server()
