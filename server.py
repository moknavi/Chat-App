import socket
import datetime

connection_socket = socket.socket(socket.AF_INET)
connection_socket.bind(("127.0.0.1", 10000))
connection_socket.listen()
communication_socket, client_adress = connection_socket.accept()

def message_len(message):
    return str(len(message.encode()))

def send_message(message):
    size = message_len(message)
    communication_socket.send(size.encode())
    communication_socket.send(message.encode())
    
def recv_message():
    size = int(communication_socket.recv(1024).decode())
    message = communication_socket.recv(size)
    print("[{}] {} Bytes {}".format(str(datetime.datetime.now()), str(size), message.decode()))

while True:
    recv_message()

    message = input("[{}] ".format(str(datetime.datetime.now())))
    size = message_len(message)
    if not message:
        send_message(message)
        communication_socket.close()
        break
    else:
        send_message(message)
    
connection_socket.close()