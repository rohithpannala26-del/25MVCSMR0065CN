
import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

try:
    # Create a TCP socket
    client_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    while True:
        # Accept domain name from user
        domain = input("\nEnter domain name (or 'exit' to stop): ").strip()

        # Stop the client
        if domain.lower() == "exit":
            print("DNS Client stopped.")
            break

        if not domain:
            print("Please enter a valid domain name.")
            continue

        # Send domain name to server
        client_socket.sendall(domain.encode())

        # Receive response from server
        response = client_socket.recv(4096).decode()

        # Display result
        print("\nDNS Resolution Result:")
        print(response)

except ConnectionRefusedError:
    print("Error: DNS server is not running.")

except OSError as error:
    print("Network error:", error)

finally:
    client_socket.close()
