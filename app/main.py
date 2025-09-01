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

    request_lines = request.splitlines()
    first_line = request_lines[0]

    method, path, version = first_line.split(" ")

    if path == "/":
        response = "HTTP/1.1 200 OK\r\n\r\n"
    elif path.startswith("/echo/"):
        msg = path[len("/echo/"):]
        body = msg
        headers = (
            "Content-Type: text/plain\r\n"
            f"Content-Length: {len(body)}\r\n"
        )
        response = f"HTTP/1.1 200 OK\r\n{headers}\r\n{body}"
    else:
        response = "HTTP/1.1 404 Not Found\r\n\r\n"

    print(f"""\
        ------- Response -------
        {response}
        -----------------------
    """)
    
    client_connection.sendall(response.encode())

if __name__ == "__main__":
    main()