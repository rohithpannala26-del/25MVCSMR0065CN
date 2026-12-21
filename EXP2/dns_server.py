
import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Allow address reuse
server_socket.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

# Bind socket to address
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    # Accept client connection
    client_socket, address = server_socket.accept()
    print("\nConnected to:", address)

    with client_socket:
        while True:
            try:
                # Receive domain name from client
                data = client_socket.recv(1024)

                if not data:
                    print("Client disconnected.")
                    break

                domain = data.decode().strip()
                print("Received domain:", domain)

                # Resolve domain name
                try:
                    ip_addresses = socket.gethostbyname_ex(domain)[2]

                    if ip_addresses:
                        response = "IP Address(es): " + ", ".join(ip_addresses)
                    else:
                        response = "No IP address found."

                except socket.gaierror:
                    response = "Error: Domain name could not be resolved."

                # Send result to client
                client_socket.sendall(response.encode())
                print("Response sent:", response)

            except UnicodeDecodeError:
                response = "Error: Invalid query received."
                client_socket.sendall(response.encode())

print("DNS Server stopped.")

# Close server socket when shutting down
server_socket.close()
