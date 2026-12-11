from database import conectar


def registrar_dentista(nombre):
    """
    Registra un nuevo dentista en la base de datos.
    """

    # Validar que el nombre no esté vacío
    if not nombre.strip():
        print("Error: el nombre del dentista es obligatorio.")
        return False

    try:
        # Conectar con la base de datos
        conexion = conectar()

        # Insertar el dentista
        conexion.execute(
            """
            INSERT INTO DENTISTA (nombre)
            VALUES (?)
            """,
            (nombre.strip(),)
        )

        # Guardar los cambios
        conexion.commit()
        conexion.close()

        print("Dentista registrado correctamente.")
        return True

    except Exception as error:
        print("Error al registrar el dentista:", error)
        return False