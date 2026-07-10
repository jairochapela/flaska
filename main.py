import secrets

from flask import Flask, abort, render_template, request

from model import Nota
from config import APP_BASE_URL

app = Flask(__name__)

@app.get("/")
def home():
    # Mostrar el formulario de crear nota
    return render_template('crear_nota.html')

@app.post("/")
def nueva_nota():
    # Procesamiento del formulario de crear nota
    titulo = request.form['titulo']
    contenido = request.form['contenido']
    codigo = secrets.token_urlsafe(30)
    nota = Nota(codigo=codigo, titulo=titulo, texto=contenido, created_at=None)
    nota.save()
    return render_template('enlace.html', nota=nota, base_url=APP_BASE_URL)

@app.get("/<codigo>")
def acceder_nota(codigo):
    nota = Nota.get(codigo)
    if nota:
        # si hay nota, mostramos la página para acceder
        return render_template("ver_nota.html", nota=nota, revelar=False)
    else:
        # si no se encuentra la nota, mostramos error
        abort(404, "No existe esa nota")

@app.post("/<codigo>")
def ver_y_borrar_nota(codigo):
    nota = Nota.get(codigo)
    if nota:
        # si hay nota, mostramos la página con la nota y borramos
        nota.delete()
        return render_template("ver_nota.html", nota=nota, revelar=True)
    else:
        # si no se encuentra la nota, mostramos error
        abort(404, "No existe esa nota")    