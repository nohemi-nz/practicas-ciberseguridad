from flask import Flask, render_template, request, redirect, url_for, flash
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature

import os
from werkzeug.utils import secure_filename


app = Flask(__name__)
app.secret_key = "clave-secreta"

# Carpetas
DOCUMENTOS = "documentos"
FIRMAS = "firmas"
CLAVES = "claves"

os.makedirs(DOCUMENTOS, exist_ok=True)
os.makedirs(FIRMAS, exist_ok=True)

def cargar_clave_privada():

    with open(
        os.path.join(CLAVES, "private_key.pem"),
        "rb"
    ) as archivo:

        return serialization.load_pem_private_key(
            archivo.read(),
            password=None
        )

def cargar_clave_publica():

    with open(
        os.path.join(CLAVES, "public_key.pem"),
        "rb"
    ) as archivo:

        return serialization.load_pem_public_key(
            archivo.read()
        )


@app.route("/")
def inicio():

    return render_template("index.html")


@app.route("/firmar", methods=["POST"])
def firmar():

    archivo = request.files.get("documento")

    if not archivo or archivo.filename == "":
        flash("Selecciona un documento.")
        return redirect(url_for("inicio"))

    nombre = secure_filename(archivo.filename)

    ruta_documento = os.path.join(
        DOCUMENTOS,
        nombre
    )

    # Guardar documento
    archivo.save(ruta_documento)

    # Leer contenido
    with open(ruta_documento, "rb") as f:
        contenido = f.read()

    # Obtener clave privada
    private_key = cargar_clave_privada()

    # Crear firma
    firma = private_key.sign(
        contenido,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    # Guardar firma
    ruta_firma = os.path.join(
        FIRMAS,
        nombre + ".sig"
    )

    with open(ruta_firma, "wb") as f:
        f.write(firma)

    flash("Documento firmado correctamente.")

    return redirect(url_for("inicio"))


@app.route("/verificar", methods=["POST"])
def verificar():

    archivo = request.files.get("documento")

    if not archivo or archivo.filename == "":
        flash("Selecciona un documento.")
        return redirect(url_for("inicio"))

    nombre = secure_filename(archivo.filename)

    ruta_firma = os.path.join(
        FIRMAS,
        nombre + ".sig"
    )

    # Comprobar que exista la firma
    if not os.path.exists(ruta_firma):
        flash("No existe una firma para este documento.")
        return redirect(url_for("inicio"))

    contenido = archivo.read()

    # Leer firma
    with open(ruta_firma, "rb") as f:
        firma = f.read()

    # Obtener clave pública
    public_key = cargar_clave_publica()

    try:

        public_key.verify(
            firma,
            contenido,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        flash("✓ Documento válido. La firma es correcta.")

    except InvalidSignature:

        flash("✗ Documento no válido. La firma no coincide.")

    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)