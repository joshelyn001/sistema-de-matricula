import mysql.connector
from config import DB_CONFIG

def conectar():
    return mysql.connector.connect(**DB_CONFIG)

# ---------------------------------------------------------
# OBTENER PROGRAMAS
# ---------------------------------------------------------
def obtener_programas():
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id, nombre FROM programas")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

# ---------------------------------------------------------
# MATRICULAR ESTUDIANTE
# ---------------------------------------------------------
def matricular_estudiante(nombre, dni, programa_id, semestre):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO estudiantes (nombre, dni, programa_id, semestre)
            VALUES (%s, %s, %s, %s)
        """, (nombre, dni, programa_id, semestre))

        conn.commit()
        return cursor.lastrowid  

    except mysql.connector.Error as err:
        conn.rollback()
        raise err
    finally:
        cursor.close()
        conn.close()

# ---------------------------------------------------------
# VERIFICAR DNI DUPLICADO
# ---------------------------------------------------------
def verificar_dni(dni):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id FROM estudiantes WHERE dni = %s", (dni,))
        return cursor.fetchone() is not None
    finally:
        cursor.close()
        conn.close()

# ---------------------------------------------------------
# OBTENER ESTUDIANTES MATRICULADOS (ORDENADOS)
# ---------------------------------------------------------
def obtener_matriculados():
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT e.id, e.nombre, e.dni, p.nombre AS programa,
                e.semestre, e.matricula_pagada
            FROM estudiantes e
            INNER JOIN programas p ON e.programa_id = p.id
            ORDER BY p.nombre ASC, e.semestre ASC
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

# ---------------------------------------------------------
# BUSCAR POR DNI
# ---------------------------------------------------------
def buscar_por_dni(dni):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT e.id, e.nombre, e.dni, p.nombre AS programa,
                e.semestre, e.matricula_pagada
            FROM estudiantes e
            INNER JOIN programas p ON e.programa_id = p.id
            WHERE e.dni = %s
        """, (dni,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

# ---------------------------------------------------------
# BORRAR ESTUDIANTE POR ID
# ---------------------------------------------------------
def borrar_estudiante(estudiante_id):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM estudiantes WHERE id = %s", (estudiante_id,))
        conn.commit()
        return cursor.rowcount > 0  # True si se borró algo
    finally:
        cursor.close()
        conn.close()