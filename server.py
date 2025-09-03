import socket

# Configuración del servidor
HOST = '127.0.0.1'  # Dirección IP (localhost)
PORT = 65432  # Puerto para escuchar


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

            # Guardar el archivo recibido
            received_file = "received_" + file_name
            with open(received_file, 'wb') as f:
                while True:
                    # Recibir los datos en bloques
                    data = conn.recv(1024)
                    if not data:
                        break
                    f.write(data)


            # Leer e imprimir el contenido del archivo recibido
            print("\n--- Contenido del archivo recibido ---")
            try:
                with open(received_file, 'r', encoding="utf-8") as f:
                    contenido = f.read()
                    print(contenido)
            except Exception as e:
                print(f"No se pudo leer el archivo como texto: {e}")

            print("Archivo recibido exitosamente.")


if __name__ == "__main__":
    main()
