import socket

HOST = '127.0.0.1'
PORT = 65433

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
    server_socket.bind((HOST, PORT))
    print(f'Servidor UDP escuchando en {HOST}:{PORT}')

    data, client_address = server_socket.recvfrom(1024)
    mensaje = data.decode('utf-8')
    print('Mensaje recibido de', client_address)
    print('Mensaje:', mensaje)

    respuesta = f'Servidor UDP recibió: {mensaje}'
    server_socket.sendto(respuesta.encode('utf-8'), client_address)
    print('Respuesta enviada al cliente UDP.')
