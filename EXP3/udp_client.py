
import socket

# Create UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server IP address and port number
server_address = ("127.0.0.1", 12345)

print("UDP Client Started")

try:
    while True:
        # Get message from user
        message = input("Enter message (exit to quit): ")

        # Exit condition
        if message.lower() == "exit":
            print("Client closed")
            break

        # Send message to server
        client_socket.sendto(
            message.encode(),
            server_address
        )

        # Receive response from server
        response, server = client_socket.recvfrom(1024)

        print("Server Response:", response.decode())

except KeyboardInterrupt:
    print("\nClient interrupted")

except socket.error as e:
    print("Socket Error:", e)

finally:
    # Close socket
    client_socket.close()
