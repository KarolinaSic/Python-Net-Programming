import socket
import time

server_port = 21060
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

input_s = input("Enter message: ")

client_socket.sendto(bytes(input_s, encoding='utf8'), ('127.0.0.1', server_port))
date1 = time.time()

input_s_modified, address = client_socket.recvfrom(65535)
date2 = time.time()

time_period = (date2 - date1) * 1000

print('[CLIENT] Response from server {}, is: "{}"'.format(address, str(input_s_modified.decode('utf8'))))
print('From sending a message to getting a response from server {}'.format(round(time_period, 3)), 'miliseconds have passed.')

client_socket.close()
