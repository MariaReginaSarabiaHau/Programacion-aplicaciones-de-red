import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f'Servidor TCP escuchando en {HOST}:{PORT}')

    conn, addr = server_socket.accept()
    with conn:
        print('Conexión establecida desde', addr)
        data = conn.recv(1024)
        if not data:
            print('No se recibió ningún mensaje.')
        else:
            mensaje = data.decode('utf-8')
            print('Mensaje recibido:', mensaje)
            respuesta = f'Servidor TCP recibió: {mensaje}'
            conn.sendall(respuesta.encode('utf-8'))
            print('Respuesta enviada al cliente.')

    print('Conexión TCP cerrada.')
