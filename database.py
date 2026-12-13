
import sqlite3
from pathlib import Path

# Obtener la carpeta principal del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent

# Ruta de la base de datos
RUTA_DB = CARPETA_PROYECTO / "db" / "consultorio.db"

# Ruta del archivo que contiene la estructura de las tablas
RUTA_SCHEMA = CARPETA_PROYECTO / "db" / "schema.sql"


def conectar():
    """
    Establece la conexión con la base de datos.
    Si la base de datos o sus tablas no existen,
    las crea automáticamente.
    """

    # Crear la carpeta db si no existe
    RUTA_DB.parent.mkdir(parents=True, exist_ok=True)

    conexion = sqlite3.connect(RUTA_DB)

    # Activar las llaves foráneas
    conexion.execute("PRAGMA foreign_keys = ON")

    # Crear las tablas si todavía no existen
    with open(RUTA_SCHEMA, "r", encoding="utf-8") as archivo:
        esquema = archivo.read()

    conexion.executescript(esquema)

    # Insertar los estados iniciales si no existen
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


def probar_conexion():
    """
    Comprueba que la conexión funciona.
    """

    conexion = None

    try:
        conexion = conectar()

        print("Conexión con la base de datos exitosa.")

    except sqlite3.Error as error:
        print("Error al conectar:", error)

    finally:
        if conexion is not None:
            conexion.close()
