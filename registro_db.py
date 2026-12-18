import sqlite3

DB_NAME = "trabajos.db"

def conectar():
    conexion = sqlite3.connect(DB_NAME)
    conexion.execute("""
    CREATE TABLE IF NOT EXISTS trabajos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        tipo TEXT,
        ano INTEGER,
        descripcion TEXT
    )
    """)
    return conexion


def agregar_trabajo(trabajo):
    conexion = conectar()
    conexion.execute(
        "INSERT INTO trabajos (titulo, tipo, ano, descripcion) VALUES (?, ?, ?, ?)",
        (trabajo["titulo"], trabajo["tipo"], trabajo["ano"], trabajo["descripcion"])
    )
    conexion.commit()
    conexion.close()
    print("Trabajo guardado")

def cargar_trabajos():
    conexion = conectar()
    filas = conexion.execute(
        "SELECT id, titulo, tipo, ano, descripcion FROM trabajos"
    ).fetchall()
    conexion.close()
    trabajos = []
    for fila in filas:
        trabajos.append({
            "id": fila[0],
            "titulo": fila[1],
            "tipo": fila[2],
            "ano": fila[3],
            "descripcion": fila[4]
        })
    return trabajos


def look_for(ano):
    conexion = conectar()
    filas = conexion.execute(
        "SELECT titulo, tipo, ano, descripcion FROM trabajos WHERE ano = ?",
        (ano,)
    ).fetchall()
    conexion.close()
    if not filas:
        print("No hay coincidencias")
    for fila in filas:
        print(fila)
    return filas

def eliminar_trabajo(id):
    conexion = conectar()
    conexion.execute("DELETE FROM trabajos WHERE id = ?", (id,))
    conexion.commit()
    conexion.close()


def actualizar_trabajo(id, titulo, tipo, ano, descripcion):
    conexion = conectar()
    conexion.execute(
        "UPDATE trabajos SET titulo = ?, tipo = ?, ano = ?, descripcion = ? WHERE id = ?",
        (titulo, tipo, ano, descripcion, id)
    )
    conexion.commit()
    conexion.close()

