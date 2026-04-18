# Proyecto de Sockets TCP y UDP

## a) Implementación TCP

### Servidor TCP
- `tcp_server.py`
- Crea un socket TCP
- Escucha conexiones entrantes
- Recibe un mensaje del cliente
- Envía una respuesta
- Cierra la conexión

### Cliente TCP
- `tcp_client.py`
- Se conecta al servidor TCP
- Envía un mensaje
- Recibe la respuesta del servidor
- Muestra el resultado en consola

## b) Implementación UDP

### Servidor UDP
- `udp_server.py`
- Crea un socket UDP
- Recibe un mensaje sin conexión
- Responde al cliente usando `sendto`

### Cliente UDP
- `udp_client.py`
- Envía un mensaje al servidor UDP
- Espera la respuesta
- Muestra el resultado en consola

## c) Pruebas

### Pasos para ejecutar
1. Abrir una terminal en `c:\Users\regin\OneDrive\Escritorio\Redes`
2. Ejecutar el servidor TCP:
   ```bash
   python tcp_server.py
   ```
3. En otra terminal ejecutar el cliente TCP:
   ```bash
   python tcp_client.py
   ```
4. Verificar que el servidor imprima el mensaje recibido y que el cliente reciba la respuesta.
5. Ejecutar el servidor UDP:
   ```bash
   python udp_server.py
   ```
6. En otra terminal ejecutar el cliente UDP:
   ```bash
   python udp_client.py
   ```
7. Verificar la comunicación y tomar capturas de pantalla o guardarlas como evidencia.

## Notas
- Si quieres cambiar el mensaje, edita la variable `MENSAJE` en los clientes.
- Si necesitas manejar múltiples conexiones, se puede ampliar el servidor TCP para aceptar múltiples clientes.
