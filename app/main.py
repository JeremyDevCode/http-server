import socket

def main():
    server_socket = socket.create_server(('localhost', 4221))

    client_connection, _ = server_socket.accept()

    data = client_connection.recv(1024)
    request = data.decode()

    print(f"""\
        ------- Request -------
        {request}
        -----------------------
    """)

if __name__ == "__main__":
    main()