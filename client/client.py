import socket
import threading
from cryptography.fernet import Fernet

SERVER_IP = "127.0.0.1"
PORT = 5555

key = input("Enter server key: ").encode()
cipher = Fernet(key)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, PORT))

def receive():
    while True:
        try:
            message = client.recv(1024)
            decrypted = cipher.decrypt(message)

            print("\nFriend:", decrypted.decode())

        except:
            print("Disconnected")
            client.close()
            break

def write():
    while True:
        message = input("You: ")
        encrypted = cipher.encrypt(message.encode())

        client.send(encrypted)

threading.Thread(target=receive).start()
threading.Thread(target=write).start()
