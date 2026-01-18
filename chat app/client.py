import socket
import threading

# Client configuration
HOST = '127.0.0.1'  # Server IP (localhost for testing)
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

nickname = input("Enter your nickname: ")

def receive_messages():
    """Receive and display messages from the server."""
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == "NICK":
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("Error! Connection lost.")
            client.close()
            break

def send_messages():
    """Send messages to the server."""
    while True:
        message = f"{nickname}: {input('')}"
        client.send(message.encode('utf-8'))

# Start threads for sending and receiving messages
receive_thread = threading.Thread(target=receive_messages)
receive_thread.start()

send_thread = threading.Thread(target=send_messages)
send_thread.start()
