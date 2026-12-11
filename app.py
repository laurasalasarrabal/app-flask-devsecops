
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




@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    nombre = request.form["nombre"]
    with conectar() as conexion:
        conexion.execute(
            "UPDATE tareas SET nombre = ? WHERE id = ?",
            (nombre, id)
        )
    return redirect("/")


@app.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    with conectar() as conexion:
        conexion.execute(
            "DELETE FROM tareas WHERE id = ?",
            (id,)
        )
    return redirect("/")
@app.route("/api/tareas", methods=["GET"])
def api_tareas():
    with conectar() as conexion:
        tareas = conexion.execute(
            "SELECT id, nombre FROM tareas"
        ).fetchall()

    return {
        "tareas": [
            {"id": tarea[0], "nombre": tarea[1]}
            for tarea in tareas
        ]
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
