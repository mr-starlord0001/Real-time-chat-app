import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


def receive():
    """Receive messages from server"""
    while True:
        try:
            msg = client.recv(1024).decode()
            print(msg)
        except:
            print("Disconnected from server")
            client.close()
            break


def write():
    """Send messages to server"""
    while True:
        message = input("")
        client.send(message.encode())


# Start threads
threading.Thread(target=receive).start()
threading.Thread(target=write).start()
