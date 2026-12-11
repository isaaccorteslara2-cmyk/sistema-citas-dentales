from database import conectar
from datetime import datetime


def registrar_paciente(nombre, telefono, fecha_nacimiento, observaciones=""):
    """
    Registra un nuevo paciente en la base de datos.
    """

    # Validar que los campos obligatorios no estén vacíos
    if not nombre.strip():
        print("Error: el nombre es obligatorio.")
        return False

    if not telefono.strip():
        print("Error: el teléfono es obligatorio.")
        return False

    if not fecha_nacimiento.strip():
        print("Error: la fecha de nacimiento es obligatoria.")
        return False

    # Validar el formato de la fecha
    try:
        datetime.strptime(fecha_nacimiento, "%Y-%m-%d")
    except ValueError:
        print("Error: la fecha debe tener el formato AAAA-MM-DD.")
        return False

    # Guardar el paciente en la base de datos
    try:
        conexion = conectar()

        conexion.execute(
            """
            INSERT INTO PACIENTE
            (nombre, telefono, fecha_nacimiento, observaciones)
            VALUES (?, ?, ?, ?)
            """,
            (nombre.strip(), telefono.strip(),
             fecha_nacimiento, observaciones.strip())
        )

        conexion.commit()
        conexion.close()

        print("Paciente registrado correctamente.")
        return True

    except Exception as error:
        print("Error al registrar el paciente:", error)
        return False