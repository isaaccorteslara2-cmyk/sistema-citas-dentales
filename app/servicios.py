
from datetime import datetime, timedelta
import datos


# =====================================
# SERVICIOS DE PACIENTES
# =====================================

def registrar_paciente(nombre, telefono, fecha_nacimiento,
                       observaciones=""):

    if not nombre.strip():
        return False, "El nombre del paciente es obligatorio."

    if not telefono.strip():
        return False, "El teléfono del paciente es obligatorio."

    if not fecha_nacimiento.strip():
        return False, "La fecha de nacimiento es obligatoria."

    if len(nombre.strip()) > 100:
        return False, "El nombre no puede superar los 100 caracteres."

    if len(telefono.strip()) > 20:
        return False, "El teléfono no puede superar los 20 caracteres."

    if len(observaciones.strip()) > 500:
        return False, "Las observaciones son demasiado largas."

    try:
        fecha = datetime.strptime(
            fecha_nacimiento.strip(), "%Y-%m-%d"
        ).date()

        if fecha > datetime.today().date():
            return False, "La fecha de nacimiento no puede ser futura."

        datos.insertar_paciente(
            nombre.strip(),
            telefono.strip(),
            fecha_nacimiento.strip(),
            observaciones.strip()
        )

        return True, "Paciente registrado correctamente."

    except ValueError:
        return False, "La fecha debe tener el formato AAAA-MM-DD."

    except Exception as error:
        return False, f"No se pudo registrar el paciente: {error}"


def consultar_pacientes(busqueda=""):
    try:
        return datos.obtener_pacientes(busqueda.strip())

    except Exception as error:
        print("Error al consultar pacientes:", error)
        return []


# =====================================
# SERVICIOS DE DENTISTAS
# =====================================

def registrar_dentista(nombre):

    if not nombre.strip():
        return False, "El nombre del dentista es obligatorio."

    if len(nombre.strip()) > 100:
        return False, "El nombre no puede superar los 100 caracteres."

    try:
        datos.insertar_dentista(nombre.strip())

        return True, "Dentista registrado correctamente."

    except Exception as error:
        return False, f"No se pudo registrar el dentista: {error}"


def consultar_dentistas():
    try:
        return datos.obtener_dentistas()

    except Exception as error:
        print("Error al consultar dentistas:", error)
        return []


# =====================================
# SERVICIOS DE CITAS
# =====================================

def programar_cita(id_paciente, id_dentista, fecha,
                   hora_inicio, duracion, motivo):

    if not fecha.strip():
        return False, "La fecha es obligatoria."

    if not hora_inicio.strip():
        return False, "La hora de inicio es obligatoria."

    if not motivo.strip():
        return False, "El motivo de la cita es obligatorio."

    try:
        fecha_valida = datetime.strptime(
            fecha.strip(), "%Y-%m-%d"
        ).date()

    except ValueError:
        return False, "La fecha debe tener el formato AAAA-MM-DD."

    try:
        hora_valida = datetime.strptime(
            hora_inicio.strip(), "%H:%M"
        ).time()

    except ValueError:
        return False, "La hora debe tener el formato HH:MM."

    try:
        duracion = int(duracion)

        if duracion <= 0:
            return False, "La duración debe ser mayor que cero."

    except (ValueError, TypeError):
        return False, "La duración debe ser un número entero."

    if len(motivo.strip()) > 200:
        return False, "El motivo no puede superar los 200 caracteres."

    if fecha_valida.weekday() == 6:
        return False, "No se pueden programar citas los domingos."

    inicio = datetime.combine(fecha_valida, hora_valida)
    fin = inicio + timedelta(minutes=duracion)

    if fin.date() != inicio.date():
        return False, "La cita no puede terminar al día siguiente."

    hora_apertura = datetime.strptime("09:00", "%H:%M").time()
    hora_cierre = datetime.strptime("19:00", "%H:%M").time()

    if inicio.time() < hora_apertura:
        return False, "El horario comienza a las 09:00."

    if fin.time() > hora_cierre:
        return False, "La cita debe terminar antes de las 19:00."

    try:
        if not datos.existe_paciente(id_paciente):
            return False, "El paciente seleccionado no existe."

        if not datos.existe_dentista(id_dentista):
            return False, "El dentista seleccionado no existe."

        if datos.existe_conflicto(
            id_dentista,
            fecha.strip(),
            hora_inicio.strip(),
            duracion
        ):
            return False, "El dentista ya tiene una cita en ese horario."

        datos.insertar_cita(
            id_paciente,
            id_dentista,
            fecha.strip(),
            hora_inicio.strip(),
            duracion,
            motivo.strip()
        )

        return True, "Cita programada correctamente."

    except Exception as error:
        return False, f"No se pudo programar la cita: {error}"




# =====================================
# CONSULTA Y ADMINISTRACIÓN DE CITAS
# =====================================

def consultar_citas():
    try:
        return datos.obtener_citas()

    except Exception as error:
        print("Error al consultar citas:", error)
        return []


def consultar_agenda_dentista(id_dentista, fecha):

    if not fecha.strip():
        return False, "La fecha es obligatoria."

    try:
        fecha_valida = datetime.strptime(
            fecha.strip(), "%Y-%m-%d"
        )

    except ValueError:
        return False, "La fecha debe tener el formato AAAA-MM-DD."

    try:
        dentistas = datos.obtener_dentistas()

        dentista = next(
            (d for d in dentistas if d[0] == id_dentista),
            None
        )

        if dentista is None:
            return False, "El dentista seleccionado no existe."

        citas = datos.obtener_agenda_dentista(
            id_dentista,
            fecha.strip()
        )

        resultado = {
            "dentista": dentista[1],
            "fecha": fecha_valida.strftime("%Y-%m-%d"),
            "citas": citas
        }

        return True, resultado

    except Exception as error:
        return False, f"No se pudo consultar la agenda: {error}"




def cambiar_estado_cita(id_cita, nuevo_estado):

    transiciones_permitidas = {
        "Agendada": [
            "Confirmada",
            "Atendida",
            "Cancelada",
            "Inasistencia"
        ],
        "Confirmada": [
            "Atendida",
            "Cancelada",
            "Inasistencia"
        ],
        "Atendida": [],
        "Cancelada": [],
        "Inasistencia": []
    }

    try:
        cita = datos.obtener_datos_cita(id_cita)

        if cita is None:
            return False, "La cita indicada no existe."

        estado_actual = cita[5]

        if nuevo_estado not in transiciones_permitidas.get(
            estado_actual, []
        ):
            return False, (
                f"No se permite cambiar la cita de "
                f"{estado_actual} a {nuevo_estado}."
            )

        if nuevo_estado != "Cancelada":

            conflicto = datos.existe_conflicto(
                cita[1],
                cita[2],
                cita[3],
                cita[4],
                excluir_id=id_cita
            )

            if conflicto:
                return False, (
                    "No se puede cambiar el estado: "
                    "el dentista ya tiene otra cita en ese horario."
                )

        datos.actualizar_estado_cita(
            id_cita,
            nuevo_estado
        )

        return True, "El estado de la cita se actualizó correctamente."

    except Exception as error:
        return False, f"No se pudo cambiar el estado: {error}"


