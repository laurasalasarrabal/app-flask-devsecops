
import os
import sqlite3

from flask import Flask, redirect, render_template, request

app = Flask(__name__)
DB = os.getenv("DB_PATH", "tareas.db")


def conectar():
    conexion = sqlite3.connect(DB)
    conexion.execute(
        "CREATE TABLE IF NOT EXISTS tareas "
        "(id INTEGER PRIMARY KEY, nombre TEXT NOT NULL)"
    )
    return conexion


@app.route("/")
def index():
    with conectar() as conexion:
        tareas = conexion.execute("SELECT * FROM tareas").fetchall()
    return render_template("index.html", tareas=tareas)


@app.route("/crear", methods=["POST"])
def crear():
    nombre = request.form["nombre"]
    with conectar() as conexion:
        conexion.execute(
            "INSERT INTO tareas (nombre) VALUES (?)", (nombre,)
        )
    return redirect("/")


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

