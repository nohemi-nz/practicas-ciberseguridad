import rsa
import hashlib
import os
def generar_llaves():
    if not os.path.exists("public_key.pem") or not os.path.exists("private_key.pem"):
        (pubkey, privkey) = rsa.newkeys(2048)
        with open("public_key.pem", "wb") as f:
            f.write(pubkey.save_pkcs1("PEM"))
        with open("private_key.pem", "wb") as f:
            f.write(privkey.save_pkcs1("PEM"))
        print("Llaves generadas correctamente.")

def cargar_llaves():
    with open("public_key.pem", "rb") as f:
        pubkey = rsa.PublicKey.load_pkcs1(f.read())
    with open("private_key.pem", "rb") as f:
        privkey = rsa.PrivateKey.load_pkcs1(f.read())
    return pubkey, privkey

def hash_documento(documento_path):
    sha = hashlib.sha256()
    with open(documento_path, "rb") as file:
        for bloque in iter(lambda: file.read(2048), b""):
            sha.update(bloque)
    return sha.digest()  

def firmar_documento(documento_path, privkey):
    hash_doc = hash_documento(documento_path)
    firma = rsa.sign(hash_doc, privkey, "SHA-256")
    with open("firma_documento.bin", "wb") as file:
        file.write(firma)
    print("Documento firmado correctamente.")

def verificar_firma(documento_path, pubkey):
    hash_doc = hash_documento(documento_path)
    try:
        with open("firma_documento.bin", "rb") as file:
            firma = file.read()
        rsa.verify(hash_doc, firma, pubkey)
        print("La firma es válida. El documento no ha sido alterado.")
    except rsa.VerificationError:
        print("La firma no es válida. El documento ha sido alterado.")
    except Exception as e:
        print(f"Error al verificar la firma: {e}")

def menu():
    generar_llaves()
    pubkey, privkey = cargar_llaves()
    documento_path = "archivo.pdf"

    while True:
        print("**** MENÚ ****")
        print("1. Firmar documento")
        print("2. Verificar firma")
        print("3. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            firmar_documento(documento_path, privkey)
        elif opcion == "2":
            verificar_firma(documento_path, pubkey)
        elif opcion == "3":
            print("Vuelva pronto")
            break
        else:
            print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    menu()