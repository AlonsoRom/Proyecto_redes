import socket

# Configuración del cliente
HOST = '127.0.0.1'  # Dirección IP del servidor
PORT = 65432        # Puerto del servidor

def main():

    # Creamos un socket TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

        # Conectar al servidor
        s.connect((HOST, PORT))
        print("Conectado al servidor.")
        
        file_to_send = "Ejemplo_file.txt"  # Nombre del archivo a enviar
        
        # Enviar el nombre del archivo
        s.sendall(file_to_send.encode())
        print(f"Enviando archivo: {file_to_send}")
        
        # Abrir el archivo para lectura binaria
        with open(file_to_send, 'rb') as f:
            while True:

                # Leer el archivo en bloques
                bytes_read = f.read(1024)
                if not bytes_read:
                    break

                # Enviar los datos al servidor
                s.sendall(bytes_read)
        
        print("Archivo enviado exitosamente.")

if __name__ == "__main__":
    main()