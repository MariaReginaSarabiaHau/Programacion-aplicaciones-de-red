import socket

HOST = '127.0.0.1'
PORT = 65433
MENSAJE = 'Hola servidor UDP, este es el cliente.'

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
    print(f'Enviando mensaje UDP a {HOST}:{PORT}...')
    client_socket.sendto(MENSAJE.encode('utf-8'), (HOST, PORT))
    data, server_address = client_socket.recvfrom(1024)
    respuesta = data.decode('utf-8')
    print('Respuesta recibida del servidor UDP:', respuesta)
