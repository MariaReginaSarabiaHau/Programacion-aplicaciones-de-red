import socket
import threading
import time

HOST = '127.0.0.1'
TCP_PORT = 65432
UDP_PORT = 65433

tcp_ready = threading.Event()
udp_ready = threading.Event()


def tcp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, TCP_PORT))
        server_socket.listen(1)
        print(f'[TCP SERVER] Listening on {HOST}:{TCP_PORT}', flush=True)
        tcp_ready.set()
        conn, addr = server_socket.accept()
        with conn:
            print('[TCP SERVER] Connection from', addr, flush=True)
            data = conn.recv(1024)
            mensaje = data.decode('utf-8')
            print('[TCP SERVER] Received:', mensaje, flush=True)
            respuesta = f"TCP server received: {mensaje}"
            conn.sendall(respuesta.encode('utf-8'))
            print('[TCP SERVER] Response sent', flush=True)


def tcp_client():
    tcp_ready.wait(timeout=5)
    time.sleep(0.1)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, TCP_PORT))
        mensaje = 'Hello TCP server from client.'
        print('[TCP CLIENT] Sending:', mensaje, flush=True)
        client_socket.sendall(mensaje.encode('utf-8'))
        respuesta = client_socket.recv(1024).decode('utf-8')
        print('[TCP CLIENT] Received:', respuesta, flush=True)


def udp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
        server_socket.bind((HOST, UDP_PORT))
        print(f'[UDP SERVER] Listening on {HOST}:{UDP_PORT}', flush=True)
        udp_ready.set()
        data, addr = server_socket.recvfrom(1024)
        mensaje = data.decode('utf-8')
        print('[UDP SERVER] Received from', addr, mensaje, flush=True)
        respuesta = f"UDP server received: {mensaje}"
        server_socket.sendto(respuesta.encode('utf-8'), addr)
        print('[UDP SERVER] Response sent to', addr, flush=True)


def udp_client():
    udp_ready.wait(timeout=5)
    time.sleep(0.1)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        mensaje = 'Hello UDP server from client.'
        print('[UDP CLIENT] Sending to', (HOST, UDP_PORT), mensaje, flush=True)
        client_socket.sendto(mensaje.encode('utf-8'), (HOST, UDP_PORT))
        data, addr = client_socket.recvfrom(1024)
        print('[UDP CLIENT] Received from', addr, data.decode('utf-8'), flush=True)


if __name__ == '__main__':
    tcp_thread = threading.Thread(target=tcp_server, daemon=True)
    udp_thread = threading.Thread(target=udp_server, daemon=True)

    tcp_thread.start()
    tcp_client()
    tcp_thread.join(timeout=2)

    udp_thread.start()
    udp_client()
    udp_thread.join(timeout=2)

    print('TCP and UDP tests completed.', flush=True)
