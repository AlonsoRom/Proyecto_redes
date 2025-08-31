import socket

# Configuración del servidor

HOST = '127.0.0.1'  # Dirección IP (localhost)
PORT = 65432        # Puerto para escuchar

def main():

    # Crear socket TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

        # Vincular socket a una dirección y puerto
        s.bind((HOST, PORT))

        # Poner el socket en modo de escucha
        s.listen()
        print(f"Servidor escuchando en {HOST}:{PORT}")
        
        # Aceptar una conexión entrante
        conn, addr = s.accept()
        with conn:
            print(f"Conectado por {addr}")
            
            # Recibir el nombre del archivo
            file_name = conn.recv(1024).decode()
            print(f"Recibiendo archivo: {file_name}")
            
            # Abrir el archivo para escritura binaria
            with open("received_" + file_name, 'wb') as f:
                while True:

                    # Recibir los datos en bloques
                    data = conn.recv(1024)
                    if not data:
                        break
                    f.write(data)
            
            print("Archivo recibido exitosamente.")

if __name__ == "__main__":
    main()