#Genera llave aleatoria
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

# Genera llave y nonce válidos
key_chacha = os.urandom(32)   # 256 bits
nonce_chacha = os.urandom(16) # 128 bits

data = "Mensaje a encriptar"
data2 = data.encode("UTF-8")

# Crear cifrador ChaCha20
cipher_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), mode=None)
encriptador_chacha = cipher_chacha.encryptor()
cifrado_chacha = encriptador_chacha.update(data2) + encriptador_chacha.finalize()

desencriptador_chacha = cipher_chacha.decryptor()
desencriptador_chacha = desencriptador_chacha.update(cifrado_chacha) + desencriptador_chacha.finalize()

print("Llave:", key_chacha)
print("Nonce:", nonce_chacha)
print("Cifrado:", cifrado_chacha)

print("Decifrado")
print(desencriptador_chacha.decode("UTF-8"))



