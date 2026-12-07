#Programa para contar frecuencias de palabras en un texto
#Libreria para poder generar graficas de barras
import matplotlib.pyplot as plt
#Libreria para expresiones irregulares
import re

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    contenido_limpio = contenido.lower() #Convierte todo a minisculas
    # Esta línea no hacía nada: contenido_limpio.replace("", "")
    contenido_limpio = contenido_limpio.replace("\n", "")
    contenido_limpio = contenido_limpio.replace("\t", "")
    contenido_limpio = contenido_limpio.replace("é", "e")
    contenido_limpio = contenido_limpio.replace("á", "a")
    contenido_limpio = contenido_limpio.replace("í", "i")
    contenido_limpio = contenido_limpio.replace("ó", "o")
    contenido_limpio = contenido_limpio.replace("ú", "u")
    # Elimina todo lo que no sea letra (espacios, signos, números)
    contenido_limpio = re.sub(r'[^a-z]', '', contenido_limpio)
    return contenido_limpio

#Recorre cada letra del texto, usa un diccionario para contar cuantas veces aparece cada letra
def contar_letras(contenido_limpio):
    diccionario={}
    if contenido_limpio is None:
        return None
    for letra in contenido_limpio:
        if letra in diccionario: 
            diccionario [letra]+=1
        else:
            diccionario[letra]=1
    return diccionario

#Convierte las letras del diccionario en una lista
def graficar_frecuencias(frecuencias):
     if frecuencias is None:
          return
     
    #Convierte los valores / frecuencias en otra lista
     caracteres = list(frecuencias.keys())
     valores = list(frecuencias.values())
     #Dibuja la grafica de barras con letras en X y frecuencias en Y
     plt.bar(caracteres, valores)
     plt.xlabel('Caracteres')
     plt.ylabel("Frecuencia")
     plt.title("Frecuencia de caracteres en el archivo")
     plt.show()

#Encuentra la frecuencia maxima
def identifica_moda(frecuencias):
    #Busca todas las letras que tienen esa frecuencia maxima
    max_frecuencia = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    #Devuelve una lista con las letras mas repetidas, puede ser mas de una
    return moda, max_frecuencia

def probables_llaves(moda):
    llaves = []
    for letra in moda:
        #Convierte la letra moda a su numero ASCII
        ascii_moda = ord(letra)
        #Calcula la diferencia con A y E. Posibles llaves
        letra_a = ascii_moda - ord("a")
        letra_e = ascii_moda - ord("e")
        llaves.append((letra, letra_a, letra_e))
    return llaves

def descifrar_cesar(texto, llave):
    resultado = ""
    for caracter in texto:
        if caracter.isalpha():  # solo letras
            base = ord('a') if caracter.islower() else ord('A')
            #Aplica desplazamiento inverso del cesar
            # % 26 para que el ciclo se mantenga dentro del alfabeto
            resultado += chr((ord(caracter) - base - llave) % 26 + base)
        else:
            #Si no es letra lo deja igual
            resultado += caracter
    return resultado


#Probar todas las llaves posibles
def probar_todas_llaves(texto):
    print("\nPrueba exhaustiva de todas las llaves:")
    for llave in range(26):
        print(f"Clave {llave}: {descifrar_cesar(texto, llave)}")

#Bloque principal
#Pide el nombre del archivo.
#Limpia y analiza el texto.
#Muestra las frecuencias y la moda.
#Calcula las llaves posibles.
#Imprime las llaves.
#Descifra el texto con cada llave y muestra los resultados.
if __name__=="__main__":
    nombre_archivo = input("Ingrese el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo)
    print ("Frecuencias de letras: ", frecuencias)
    graficar_frecuencias(frecuencias)
    moda, max_frecuencia = identifica_moda(frecuencias)
    print("La letra con mayor frecuencia es: ", moda)

    llaves = probables_llaves(moda)
    for letra, letra_a, letra_e in llaves:
        print(f"Para la letra '{letra}':")
        print(f" - Posible llave con 'a': {letra_a}")
        print(f" - Posible llave con 'e': {letra_e}")

        print("Texto descifrado con clave 'a':", descifrar_cesar(archivo, letra_a))
        print("Texto descifrado con clave 'e':", descifrar_cesar(archivo, letra_e))

        #Llamada para probar todas las llaves
        probar_todas_llaves(archivo)
