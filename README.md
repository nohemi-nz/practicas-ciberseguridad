# Prácticas de Ciberseguridad
Repositorio general con los scripts, configuraciones y prácticas desarrolladas para la asignatura de Ciberseguridad (Ingeniería Informática, ITSZ, 2026).

## Índice de prácticas

- **01. Cifrado César**
  - Carpeta: `practica-01-cifrado-cesar/`
  - Archivos principales: `cesar2.py`
  - Descripción: Normaliza texto con `unicodedata` y aplica cifrado y descifrado César con desplazamiento modular.

- **02. Análisis de frecuencias y criptoanálisis**
  - Carpeta: `practica-02-analisis-frecuencias-cesar/`
  - Archivos principales: `analisis.py`
  - Descripción: Analiza frecuencias de letras en archivos de texto, grafica resultados con `matplotlib`, calcula llaves candidatas y prueba todas las claves.

- **03. Cifrado polialfabético**
  - Carpeta: `practica-03-polialfabetico/`
  - Archivos principales: `polialfabetico.py`
  - Descripción: Implementa cifrado y descifrado por sustitución polialfabética mediante menú interactivo en consola.

- **04. Cifrado simétrico con ChaCha20**
  - Carpeta: `practica-04-simetrico-chacha20/`
  - Archivos principales: `simetricoChacha.py`
  - Descripción: Genera llave y nonce aleatorios y cifra/descifra texto con ChaCha20 usando `cryptography`.

- **05. Cifrado simétrico con AES-CBC**
  - Carpeta: `practica-05-simetrico-aes/`
  - Archivos principales: `simetricoAES.py`
  - Descripción: Aplica cifrado AES con relleno ANSIX923 y modo CBC utilizando `cryptography`.

- **06. Funciones hash (SHA-1 y SHA-256)**
  - Carpeta: `practica-06-funciones-hash/`
  - Archivos principales: `funcionesHash.py`
  - Descripción: Calcula resúmenes SHA-1 y SHA-256 sobre cadenas de texto y archivos de imagen en modo binario.

- **07. Llaves RSA y firma digital**
  - Carpeta: `practica-07-firma-verificacion/`
  - Archivos principales: `llaves.py`, `llavesAsimetricas.py`
  - Descripción: Genera pares de llaves RSA de 2048 bits en formato PEM y firma/verifica documentos con SHA-256.

- **08. Firma y verificación en archivos**
  - Carpeta: `practica-08-cifrado-simetrico-firma-digital/`
  - Archivos principales: `encriptamientoAsimetrico.py`
  - Descripción: Carga llaves PKCS#1, calcula hash por bloques y firma o verifica archivos mediante menú en consola.

- **09. Aplicación web de firma digital (Flask)**
  - Carpeta: `practica-09-web-firma-validacion/`
  - Archivos principales: `generarLlaves.py`, `app.py`, `templates/index.html`
  - Descripción: Genera llaves RSA y ofrece una interfaz web en Flask para firmar y verificar documentos con RSA-PSS.

- **10. Sockets TCP sin TLS**
  - Carpeta: `practica-10-sinTLS-sockets/`
  - Archivos principales: `cliente.py`, `servidor.py`
  - Descripción: Establece comunicación cliente-servidor sobre TCP sin cifrado mediante el módulo `socket`.

- **11. Certificado X.509 autofirmado y TLS**
  - Carpeta: `practica-12-certificado-tls/`
  - Archivos principales: `miCertificado.py`, `servidortls_2.py`, `cliente2_2.py`
  - Descripción: Genera llaves y certificado X.509 con `cryptography` para conexiones cliente-servidor sobre TLS.

- **12. Servidor web con DuckDNS y HTTPS**
  - Carpeta: `practica-14-ducks/`
  - Archivos principales: Configuraciones de Netplan, Apache y Certbot
  - Descripción: Publica un servidor web en Ubuntu Server vinculado a DuckDNS con certificado SSL/TLS de Let's Encrypt.

- **13. Reconocimiento de red y monitoreo web**
  - Carpeta: `practica-13-analisis-vulnerabilidades`
  - Archivos principales: Scripts de app web y comandos `nmap` / `awk`
  - Descripción: Dinámica entre Kali Linux y Ubuntu para descubrir hosts, exponer app web y monitorear conexiones y logs.


## Requisitos principales
- Python para la ejecución de los scripts de criptografía, redes y aplicaciones web.
- Librerías utilizadas según la práctica: `matplotlib`, `cryptography`, `rsa` y `flask`.
- Herramientas de red y sistemas: VirtualBox, Ubuntu Server / Linux, Kali Linux, Apache2, Certbot, Wireshark y Nmap.

## Documentación
El Manual de prácticas en formato PDF incluye la introducción, materiales, desarrollo (código, explicación y evidencias), enlaces a GitHub y bibliografía de cada práctica.
