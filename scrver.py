import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []

print("Server Started... Waiting for clients...")


def broadcast(message):
    """Send message to all connected clients"""
    for client in clients:
        client.send(message)


def handle_client(client):
    """Handle incoming messages from a client"""
    while True:
        try:
            msg = client.recv(1024)
            broadcast(msg)
        except:
            clients.remove(client)
            client.close()
            break


while True:
    client, address = server.accept()
    print(f"Connected with {address}")
    clients.append(client)

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()
