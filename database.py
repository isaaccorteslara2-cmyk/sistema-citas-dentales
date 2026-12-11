import sqlite3

# Ruta de nuestra base de datos
RUTA_DB = "db/consultorio.db"


def conectar():
    """
    Establece la conexión con la base de datos.
    """

    conexion = sqlite3.connect(RUTA_DB)

    # Activar las llaves foráneas
    conexion.execute("PRAGMA foreign_keys = ON")

    return conexion


def probar_conexion():
    """
    Comprueba que la conexión funciona.
    """

    try:
        conexion = conectar()

        print("Conexión con la base de datos exitosa.")

        conexion.close()

    except sqlite3.Error as error:

        print("Error al conectar:", error)