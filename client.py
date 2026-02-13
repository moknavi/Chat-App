import socket
import datetime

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

communication_socket = socket.socket(socket.AF_INET)
communication_socket.connect(("127.0.0.1", 10000))

while True:
    message = input("[{}] ".format(str(datetime.datetime.now())))
    
    send_message(message)
    recv_message()

