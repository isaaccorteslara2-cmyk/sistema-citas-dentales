from database import conectar
from datetime import datetime, timedelta


def programar_cita(id_paciente, id_dentista, fecha,
                   hora_inicio, duracion, motivo):
    """
    Programa una cita y verifica que el dentista esté disponible.
    """

    # 1. Validar los campos obligatorios
    if not motivo.strip():
        print("Error: el motivo de la cita es obligatorio.")
        return False

    # 2. Validar el formato de la fecha y la hora
    try:
        fecha_valida = datetime.strptime(fecha, "%Y-%m-%d")
        hora_valida = datetime.strptime(hora_inicio, "%H:%M")
    except ValueError:
        print("Error: utiliza fecha AAAA-MM-DD y hora HH:MM.")
        return False

    # 3. Validar la duración
    try:
        duracion = int(duracion)
        if duracion <= 0:
            print("Error: la duración debe ser mayor que cero.")
            return False
    except ValueError:
        print("Error: la duración debe ser un número entero.")
        return False

    # Evitar que una cita termine al día siguiente
    inicio = datetime.combine(fecha_valida.date(), hora_valida.time())
    fin = inicio + timedelta(minutes=duracion)

    if fin.date() != inicio.date():
        print("Error: la cita no puede terminar al día siguiente.")
        return False

    conexion = None

    try:
        conexion = conectar()

        # 4. Comprobar que el paciente exista
        paciente = conexion.execute(
            "SELECT id_paciente FROM PACIENTE WHERE id_paciente = ?",
            (id_paciente,)
        ).fetchone()

        if paciente is None:
            print("Error: el paciente no existe.")
            return False

        # 5. Comprobar que el dentista exista
        dentista = conexion.execute(
            "SELECT id_dentista FROM DENTISTA WHERE id_dentista = ?",
            (id_dentista,)
        ).fetchone()

        if dentista is None:
            print("Error: el dentista no existe.")
            return False

        # 6. Obtener los identificadores de los estados
        estado_agendada = conexion.execute(
            "SELECT id_estado FROM ESTADO_CITA "
            "WHERE nombre_estado = 'Agendada'"
        ).fetchone()

        estado_cancelada = conexion.execute(
            "SELECT id_estado FROM ESTADO_CITA "
            "WHERE nombre_estado = 'Cancelada'"
        ).fetchone()

        if estado_agendada is None or estado_cancelada is None:
            print("Error: no se encontraron los estados necesarios.")
            return False

        # 7. Comprobar que no existan citas empalmadas
        conflicto = conexion.execute(
            """
            SELECT id_cita
            FROM CITA
            WHERE id_dentista = ?
              AND fecha = ?
              AND id_estado != ?
              AND time(hora_inicio) < time(?, '+' || ? || ' minutes')
              AND time(hora_inicio, '+' || duracion || ' minutes') > time(?)
            """,
            (
                id_dentista,
                fecha,
                estado_cancelada[0],
                hora_inicio,
                duracion,
                hora_inicio
            )
        ).fetchone()

        if conflicto is not None:
            print("Error: el dentista ya tiene una cita en ese horario.")
            return False

        # 8. Guardar la nueva cita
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
                estado_agendada[0],
                fecha,
                hora_inicio,
                duracion,
                motivo.strip()
            )
        )

        conexion.commit()

        print("Cita programada correctamente.")
        print("Identificador de la cita:", cursor.lastrowid)

        return True

    except Exception as error:
        print("Error al programar la cita:", error)
        return False

    finally:
        if conexion is not None:
            conexion.close()


def consultar_citas():
    """
    Muestra las citas registradas con sus datos relacionados.
    """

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

        if not citas:
            print("No hay citas registradas.")
            return

        print("\n--- LISTA DE CITAS ---")

        for cita in citas:
            print("-------------------------")
            print("ID:", cita[0])
            print("Paciente:", cita[1])
            print("Dentista:", cita[2])
            print("Fecha:", cita[3])
            print("Hora:", cita[4])
            print("Duración:", cita[5], "minutos")
            print("Motivo:", cita[6])
            print("Estado:", cita[7])

    except Exception as error:
        print("Error al consultar las citas:", error)

    finally:
        if conexion is not None:
            conexion.close()