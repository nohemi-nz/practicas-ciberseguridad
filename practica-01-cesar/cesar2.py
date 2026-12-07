# Cifrado César corregido
import unicodedata

# Función para limpiar texto (quita acentos y deja solo letras y espacios)
def limpiar_texto(texto):
    texto = texto.lower()
    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
    return texto

mensaje = input("Ingrese el mensaje a encriptar: ")
llave = int(input("Ingrese la llave de encriptamiento: "))

# Limpieza del mensaje antes de encriptar
mensaje = limpiar_texto(mensaje)

texto_encriptado = ""
for letra in mensaje:
    if letra.isalpha():  # solo letras
        base = ord('a') if letra.islower() else ord('A')
        nuevo_codigo = (ord(letra) - base + llave) % 26 + base
        texto_encriptado += chr(nuevo_codigo)
    else:
        texto_encriptado += letra  # deja espacios igual

print("Texto encriptado:", texto_encriptado)

def desencriptar(texto_encriptado, llave):
    texto_desencriptado = ""
    for letra in texto_encriptado:
        if letra.isalpha():
            base = ord('a') if letra.islower() else ord('A')
            nuevo_codigo = (ord(letra) - base - llave) % 26 + base
            texto_desencriptado += chr(nuevo_codigo)
        else:
            texto_desencriptado += letra
    return texto_desencriptado

texto_desencriptado = desencriptar(texto_encriptado, llave)
print("Texto desencriptado:", texto_desencriptado)
