from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
import os

os.makedirs("claves", exist_ok=True)

# Crear clave privada
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Guardar clave privada
with open("claves/private_key.pem", "wb") as archivo:
    archivo.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
    )

# Obtener clave pública
public_key = private_key.public_key()

# Guardar clave pública
with open("claves/public_key.pem", "wb") as archivo:
    archivo.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("Claves generadas correctamente.")