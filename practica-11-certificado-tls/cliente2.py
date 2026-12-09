import socket
import ssl

host = "127.0.0.1"
puerto = 5000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)

# Desactivar validación del certificado
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE

try:
    with socket.create_connection((host, puerto)) as conexion:

        with contexto.wrap_socket(
            conexion,
            server_hostname=None
        ) as cliente:

            print("Conexion TLS realizada")
            print("Version TLS:", cliente.version())

            cliente.sendall(
                b"Conexion segura!"
            )

except Exception as e:
    print("Error:", e)