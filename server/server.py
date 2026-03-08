import socket
import threading
from cryptography.fernet import Fernet

HOST = "0.0.0.0"
PORT = 5555

key = Fernet.generate_key()
cipher = Fernet(key)

clients = []

print("Server key (share with clients):")
print(key.decode())

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)

            decrypted = cipher.decrypt(message)
            print("Message:", decrypted.decode())

            broadcast(message, client)

        except:
            clients.remove(client)
            client.close()
            break

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server running...")

while True:
    client, addr = server.accept()
    print("Connected:", addr)

    clients.append(client)

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()