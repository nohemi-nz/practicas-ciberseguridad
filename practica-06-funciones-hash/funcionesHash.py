import hashlib #Libreria de hash

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original: ", texto)
print("Hash SHA1: ", hash_fijo)

hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA256: ", hash_fijo2)

with open ("gatoBañado.jpg", "rb") as file:
    gatoBañado = file.read()
    hash_gato = hashlib.sha256(gatoBañado).hexdigest()
    file.close()
print("Hash SHA266 de gato: ", hash_gato)

with open ("gatoBañado2.jpg", "rb") as file:
    gatoBañado2 = file.read()
    hash_gato2 = hashlib.sha256(gatoBañado2).hexdigest()
    file.close()
print("Hash2 SHA266 de gato: ", hash_gato2)

