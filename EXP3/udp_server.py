
import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Bind server IP address and port number
server_socket.bind(("127.0.0.1", 12345))

print("UDP Server is running...")
print("Waiting for client messages...")

try:
    while True:
        # Receive message from client
        message, client_address = server_socket.recvfrom(1024)

        # Display received message
        print("Client Message:", message.decode())
        print("Client Address:", client_address)

        # Send response to client
        response = "Message received by UDP Server"
        server_socket.sendto(
            response.encode(),
            client_address
        )

except KeyboardInterrupt:
    print("\nUDP Server stopped.")

except socket.error as e:
    print("Socket Error:", e)

finally:
    # Close server socket
    server_socket.close()
    print("Server socket closed.")
