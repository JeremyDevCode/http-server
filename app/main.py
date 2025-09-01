import socket

def parse_request(request):
    headers = {}
    request_lines = request.splitlines("\r\n")
    first_line = request_lines[0]
    method, path, version = first_line.split(" ")

    for line in request_lines:
        if ":" in line:
            key, value = line.split(":", 1)
            formatted_key = key.strip().lower()
            formatted_value = value.strip()
            headers[formatted_key] = formatted_value

    return headers, method, path, version

def create_response(status_code, headers, body = None):
    response = f"HTTP/1.1 {status_code}\r\n"

    if headers:
        for key, value in headers.items():
            formatted_key = key.title()
            response += f"{formatted_key}: {value}\r\n"

    if body:
        response += f"Content-Length: {len(body)}\r\n"

    response += "\r\n"
    return response.encode() + (body or b"")

def main():
    server_socket = socket.create_server(('localhost', 4221))

    client_connection, _ = server_socket.accept()

    data = client_connection.recv(1024)
    request = data.decode()

    
    headers, _, path, _ = parse_request(request)

    if path == "/":
        response = create_response(200, headers)
    elif path.startswith("/echo/"):
        msg = path[len("/echo/"):]
        body = msg.encode()
        headers["Content-Type"] = "text/plain"
        response = create_response(200, headers, body)
    elif path.startswith("/user-agent"):
        response = create_response(200, headers, headers["user-agent"].encode())
    else:
        response = create_response(404, headers)

    print(f"""\
        ------- Response -------
        {response}
        -----------------------
    """)
    
    client_connection.sendall(response)

if __name__ == "__main__":
    main()