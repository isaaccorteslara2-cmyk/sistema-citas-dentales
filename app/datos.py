import sqlite3
from pathlib import Path


# =====================================
# RUTAS DEL PROYECTO
# =====================================

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_DB = CARPETA_PROYECTO / "db" / "consultorio.db"

RUTA_SCHEMA = CARPETA_PROYECTO / "db" / "schema.sql"


# =====================================
# CONEXIÓN A LA BASE DE DATOS
# =====================================

def conectar():
    """
    Establece la conexión con la base de datos.
    Si las tablas no existen, las crea automáticamente.
    """

    RUTA_DB.parent.mkdir(parents=True, exist_ok=True)

    conexion = sqlite3.connect(RUTA_DB)

    conexion.execute("PRAGMA foreign_keys = ON")

    with open(RUTA_SCHEMA, "r", encoding="utf-8") as archivo:
        esquema = archivo.read()

    conexion.executescript(esquema)

    estados = [
        ("Agendada",),
        ("Confirmada",),
        ("Atendida",),
        ("Cancelada",),
        ("Inasistencia",)
    ]

    conexion.executemany(
        """
        INSERT OR IGNORE INTO ESTADO_CITA (nombre_estado)
        VALUES (?)
        """,
        estados
    )

    conexion.commit()

    return conexion

# =====================================
# OPERACIONES DE PACIENTES
# =====================================

def insertar_paciente(nombre, telefono, fecha_nacimiento, observaciones):
    conexion = None

    try:
        conexion = conectar()

        conexion.execute(
            """
            INSERT INTO PACIENTE
            (nombre, telefono, fecha_nacimiento, observaciones)
            VALUES (?, ?, ?, ?)
            """,
            (nombre, telefono, fecha_nacimiento, observaciones)
        )

        conexion.commit()

    finally:
        if conexion is not None:
            conexion.close()


def obtener_pacientes(busqueda=""):
    conexion = None

    try:
        conexion = conectar()

        pacientes = conexion.execute(
            """
            SELECT id_paciente, nombre, telefono,
                   fecha_nacimiento, observaciones
            FROM PACIENTE
            WHERE nombre LIKE ? OR telefono LIKE ?
            ORDER BY nombre
            """,
            (f"%{busqueda}%", f"%{busqueda}%")
        ).fetchall()

        return pacientes

    finally:
        if conexion is not None:
            conexion.close()


# =====================================
# OPERACIONES DE DENTISTAS
# =====================================

def insertar_dentista(nombre):
    conexion = None

    try:
        conexion = conectar()

        conexion.execute(
            """
            INSERT INTO DENTISTA (nombre)
            VALUES (?)
            """,
            (nombre,)
        )

        conexion.commit()

    finally:
        if conexion is not None:
            conexion.close()


def obtener_dentistas():
    conexion = None

    try:
        conexion = conectar()

        dentistas = conexion.execute(
            """
            SELECT id_dentista, nombre
            FROM DENTISTA
            ORDER BY nombre
            """
        ).fetchall()

        return dentistas

    finally:
        if conexion is not None:
            conexion.close()

# =====================================
# OPERACIONES DE CITAS
# =====================================

def obtener_estado_id(nombre_estado):
    conexion = None

    try:
        conexion = conectar()

        estado = conexion.execute(
            """
            SELECT id_estado
            FROM ESTADO_CITA
            WHERE nombre_estado = ?
            """,
            (nombre_estado,)
        ).fetchone()

        return estado[0] if estado else None

    finally:
        if conexion is not None:
            conexion.close()


def existe_paciente(id_paciente):
    conexion = None

    try:
        conexion = conectar()

        resultado = conexion.execute(
            """
            SELECT id_paciente
            FROM PACIENTE
            WHERE id_paciente = ?
            """,
            (id_paciente,)
        ).fetchone()

        return resultado is not None

    finally:
        if conexion is not None:
            conexion.close()


def existe_dentista(id_dentista):
    conexion = None

    try:
        conexion = conectar()

        resultado = conexion.execute(
            """
            SELECT id_dentista
            FROM DENTISTA
            WHERE id_dentista = ?
            """,
            (id_dentista,)
        ).fetchone()

        return resultado is not None

    finally:
        if conexion is not None:
            conexion.close()



def existe_conflicto(id_dentista, fecha, hora_inicio, duracion,
                     excluir_id=None):
    conexion = None

    try:
        conexion = conectar()

        estado_cancelada = obtener_estado_id("Cancelada")

        if estado_cancelada is None:
            raise ValueError("No se encontró el estado Cancelada.")

        consulta = """
            SELECT id_cita
            FROM CITA
            WHERE id_dentista = ?
              AND fecha = ?
              AND id_estado != ?
              AND time(hora_inicio) < time(?, '+' || ? || ' minutes')
              AND time(hora_inicio, '+' || duracion || ' minutes') > time(?)
        """

        parametros = [
            id_dentista,
            fecha,
            estado_cancelada,
            hora_inicio,
            duracion,
            hora_inicio
        ]

        if excluir_id is not None:
            consulta += " AND id_cita != ?"
            parametros.append(excluir_id)

        conflicto = conexion.execute(
            consulta,
            parametros
        ).fetchone()

        return conflicto is not None

    finally:
        if conexion is not None:
            conexion.close()



def insertar_cita(id_paciente, id_dentista, fecha,
                  hora_inicio, duracion, motivo):
    conexion = None

    try:
        conexion = conectar()

        estado_agendada = obtener_estado_id("Agendada")

        if estado_agendada is None:
            raise ValueError("No se encontró el estado Agendada.")

        cursor = conexion.execute(
            """
            INSERT INTO CITA
            (id_paciente, id_dentista, id_estado,
             fecha, hora_inicio, duracion, motivo)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                id_paciente,
                id_dentista,
                estado_agendada,
                fecha,
                hora_inicio,
                duracion,
                motivo
            )
        )

        conexion.commit()

        return cursor.lastrowid

    finally:
        if conexion is not None:
            conexion.close()


def obtener_datos_cita(id_cita):
    conexion = None

    try:
        conexion = conectar()

        cita = conexion.execute(
            """
            SELECT
                CITA.id_cita,
                CITA.id_dentista,
                CITA.fecha,
                CITA.hora_inicio,
                CITA.duracion,
                ESTADO_CITA.nombre_estado
            FROM CITA
            INNER JOIN ESTADO_CITA
                ON CITA.id_estado = ESTADO_CITA.id_estado
            WHERE CITA.id_cita = ?
            """,
            (id_cita,)
        ).fetchone()

        return cita

    finally:
        if conexion is not None:
            conexion.close()


def obtener_citas():
    conexion = None

    try:
        conexion = conectar()

        citas = conexion.execute(
            """
            SELECT
                CITA.id_cita,
                PACIENTE.nombre,
                DENTISTA.nombre,
                CITA.fecha,
                CITA.hora_inicio,
                CITA.duracion,
                CITA.motivo,
                ESTADO_CITA.nombre_estado
            FROM CITA
            INNER JOIN PACIENTE
                ON CITA.id_paciente = PACIENTE.id_paciente
            INNER JOIN DENTISTA
                ON CITA.id_dentista = DENTISTA.id_dentista
            INNER JOIN ESTADO_CITA
                ON CITA.id_estado = ESTADO_CITA.id_estado
            ORDER BY CITA.fecha, CITA.hora_inicio
            """
        ).fetchall()

        return citas

    finally:
        if conexion is not None:
            conexion.close()


def obtener_agenda_dentista(id_dentista, fecha):
    conexion = None

    try:
        conexion = conectar()

        estado_cancelada = obtener_estado_id("Cancelada")

        citas = conexion.execute(
            """
            SELECT
                CITA.id_cita,
                PACIENTE.nombre,
                CITA.hora_inicio,
                CITA.duracion,
                CITA.motivo,
                ESTADO_CITA.nombre_estado
            FROM CITA
            INNER JOIN PACIENTE
                ON CITA.id_paciente = PACIENTE.id_paciente
            INNER JOIN ESTADO_CITA
                ON CITA.id_estado = ESTADO_CITA.id_estado
            WHERE CITA.id_dentista = ?
              AND CITA.fecha = ?
              AND CITA.id_estado != ?
            ORDER BY CITA.hora_inicio
            """,
            (id_dentista, fecha, estado_cancelada)
        ).fetchall()

        return citas

    finally:
        if conexion is not None:
            conexion.close()

def obtener_cita(id_cita):
    conexion = None

    try:
        conexion = conectar()

        cita = conexion.execute(
            """
            SELECT id_cita, id_estado
            FROM CITA
            WHERE id_cita = ?
            """,
            (id_cita,)
        ).fetchone()

        return cita

    finally:
        if conexion is not None:
            conexion.close()


def actualizar_estado_cita(id_cita, nuevo_estado):
    conexion = None

    try:
        conexion = conectar()

        estado = conexion.execute(
            """
            SELECT id_estado
            FROM ESTADO_CITA
            WHERE nombre_estado = ?
            """,
            (nuevo_estado,)
        ).fetchone()

        if estado is None:
            raise ValueError("El estado indicado no existe.")

        conexion.execute(
            """
            UPDATE CITA
            SET id_estado = ?
            WHERE id_cita = ?
            """,
            (estado[0], id_cita)
        )

        conexion.commit()

    finally:
        if conexion is not None:
            conexion.close()