import socket

HOST = '127.0.0.1'
PORT = 65432
MENSAJE = 'Hola servidor TCP, este es el cliente.'

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    print(f'Conectando al servidor TCP en {HOST}:{PORT}...')
    client_socket.connect((HOST, PORT))
    client_socket.sendall(MENSAJE.encode('utf-8'))
    print('Mensaje enviado:', MENSAJE)

    data = client_socket.recv(1024)
    respuesta = data.decode('utf-8')
    print('Respuesta recibida del servidor:', respuesta)
