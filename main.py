import secrets

from flask import Flask, render_template, request

from model import Nota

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
    codigo = secrets.token_urlsafe(20)
    nota = Nota(codigo=codigo, titulo=titulo, texto=contenido, created_at=None)
    nota.save()
    return render_template('enlace.html', nota=nota)