from database import conectar
from datetime import datetime, timedelta


def programar_cita(id_paciente, id_dentista, fecha,
                   hora_inicio, duracion, motivo):
    """
    Programa una cita y verifica que el dentista esté disponible.
    Devuelve el resultado y un mensaje específico.
    """

    # 1. Validar campos obligatorios
    if not fecha.strip():
        return False, "La fecha es obligatoria."

    if not hora_inicio.strip():
        return False, "La hora es obligatoria."

    if not motivo.strip():
        return False, "El motivo de la cita es obligatorio."

    # 2. Validar fecha
    try:
        fecha_valida = datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        return False, "La fecha debe tener el formato AAAA-MM-DD."

    # 3. Validar hora
    try:
        hora_valida = datetime.strptime(hora_inicio, "%H:%M")
    except ValueError:
        return False, "La hora debe tener el formato HH:MM."

    # 4. Validar duración
    try:
        duracion = int(duracion)
        if duracion <= 0:
            return False, "La duración debe ser mayor que cero."
    except (ValueError, TypeError):
        return False, "La duración debe ser un número entero."

    inicio = datetime.combine(
        fecha_valida.date(), hora_valida.time()
    )
    fin = inicio + timedelta(minutes=duracion)

    if fin.date() != inicio.date():
        return False, "La cita no puede terminar al día siguiente."

    # 5. Validar días y horario de atención
    if fecha_valida.weekday() == 6:
        return False, "No se pueden programar citas los domingos."

    hora_apertura = datetime.strptime("09:00", "%H:%M").time()
    hora_cierre = datetime.strptime("19:00", "%H:%M").time()

    if inicio.time() < hora_apertura:
        return False, "El horario de atención comienza a las 09:00."

    if fin.time() > hora_cierre:
        return False, "La cita debe terminar antes de las 19:00."

    conexion = None

    try:
        conexion = conectar()

        # 5. Comprobar que el paciente exista
        paciente = conexion.execute(
            "SELECT id_paciente FROM PACIENTE WHERE id_paciente = ?",
            (id_paciente,)
        ).fetchone()

        if paciente is None:
            return False, "El paciente seleccionado no existe."

        # 6. Comprobar que el dentista exista
        dentista = conexion.execute(
            "SELECT id_dentista FROM DENTISTA WHERE id_dentista = ?",
            (id_dentista,)
        ).fetchone()

        if dentista is None:
            return False, "El dentista seleccionado no existe."

        # 7. Obtener los estados necesarios
        estado_agendada = conexion.execute(
            "SELECT id_estado FROM ESTADO_CITA "
            "WHERE nombre_estado = 'Agendada'"
        ).fetchone()

        estado_cancelada = conexion.execute(
            "SELECT id_estado FROM ESTADO_CITA "
            "WHERE nombre_estado = 'Cancelada'"
        ).fetchone()

        if estado_agendada is None or estado_cancelada is None:
            return False, "No se encontraron los estados necesarios."

        # 8. Comprobar que no existan citas empalmadas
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
            return False, "El dentista ya tiene una cita en ese horario."

        # 9. Guardar la cita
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

        return True, f"Cita programada correctamente. ID: {cursor.lastrowid}"

    except Exception as error:
        return False, f"No se pudo guardar la cita: {error}"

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


def consultar_agenda_dentista(id_dentista, fecha):
    """
    Consulta las citas de un dentista en una fecha específica,
    ordenadas por hora de inicio.
    """

    conexion = None

    try:
        # Validar fecha
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            return False, "La fecha debe tener el formato AAAA-MM-DD."

        conexion = conectar()

        # Comprobar que el dentista exista
        dentista = conexion.execute(
            "SELECT nombre FROM DENTISTA WHERE id_dentista = ?",
            (id_dentista,)
        ).fetchone()

        if dentista is None:
            return False, "El dentista seleccionado no existe."

        # Consultar agenda del día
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
              AND ESTADO_CITA.nombre_estado != 'Cancelada'
            ORDER BY CITA.hora_inicio
            """,
            (id_dentista, fecha)
        ).fetchall()

        return True, {
            "dentista": dentista[0],
            "fecha": fecha,
            "citas": citas
        }

    except Exception as error:
        return False, f"No se pudo consultar la agenda: {error}"

    finally:
        if conexion is not None:
            conexion.close()


def cambiar_estado_cita(id_cita, nuevo_estado):
    """
    Cambia el estado de una cita.
    Permite confirmar o cancelar una cita.
    """

    conexion = None

    try:
        conexion = conectar()

        # 1. Comprobar que la cita exista
        cita = conexion.execute(
            "SELECT id_estado FROM CITA WHERE id_cita = ?",
            (id_cita,)
        ).fetchone()

        if cita is None:
            return False, "La cita seleccionada no existe."

        # 2. Comprobar que el nuevo estado sea válido
        if nuevo_estado not in (
            "Confirmada",
            "Cancelada",
            "Atendida",
            "Inasistencia"
        ):
            return False, "El estado seleccionado no es válido."


        # 3. Obtener el ID del nuevo estado
        estado = conexion.execute(
            "SELECT id_estado FROM ESTADO_CITA WHERE nombre_estado = ?",
            (nuevo_estado,)
        ).fetchone()

        if estado is None:
            return False, "No se encontró el estado solicitado."

        # 4. Actualizar el estado de la cita
        conexion.execute(
            "UPDATE CITA SET id_estado = ? WHERE id_cita = ?",
            (estado[0], id_cita)
        )

        conexion.commit()

        return True, f"La cita se cambió a estado: {nuevo_estado}."

    except Exception as error:
        return False, f"No se pudo cambiar el estado: {error}"

    finally:
        if conexion is not None:
            conexion.close()