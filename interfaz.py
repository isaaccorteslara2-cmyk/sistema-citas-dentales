
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from pacientes import registrar_paciente as guardar_paciente
from dentistas import registrar_dentista as guardar_dentista
from database import conectar
from citas import programar_cita as programar_cita_db
# =====================================
# VENTANA PRINCIPAL
# =====================================

ventana = tk.Tk()
ventana.title("Sistema de Citas Dentales")
ventana.geometry("700x500")
ventana.resizable(False, False)


# =====================================
# ENCABEZADO
# =====================================

titulo = tk.Label(
    ventana,
    text="SISTEMA DE CITAS DENTALES",
    font=("Arial", 20, "bold")
)
titulo.pack(pady=25)

subtitulo = tk.Label(
    ventana,
    text="Administración de pacientes y citas",
    font=("Arial", 11)
)
subtitulo.pack(pady=5)


# =====================================
# MENÚ PRINCIPAL
# =====================================

marco_menu = tk.Frame(ventana)
marco_menu.pack(pady=30)



def registrar_paciente():
    ventana_paciente = tk.Toplevel(ventana)
    ventana_paciente.title("Registrar paciente")
    ventana_paciente.geometry("400x400")
    ventana_paciente.resizable(False, False)

    tk.Label(
        ventana_paciente,
        text="REGISTRO DE PACIENTE",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    tk.Label(ventana_paciente, text="Nombre completo:").pack()
    entrada_nombre = tk.Entry(ventana_paciente, width=40)
    entrada_nombre.pack(pady=5)

    tk.Label(ventana_paciente, text="Teléfono:").pack()
    entrada_telefono = tk.Entry(ventana_paciente, width=40)
    entrada_telefono.pack(pady=5)

    tk.Label(
        ventana_paciente,
        text="Fecha de nacimiento (AAAA-MM-DD):"
    ).pack()
    entrada_fecha = tk.Entry(ventana_paciente, width=40)
    entrada_fecha.pack(pady=5)

    tk.Label(ventana_paciente, text="Observaciones:").pack()
    entrada_observaciones = tk.Entry(
        ventana_paciente, width=40
    )
    entrada_observaciones.pack(pady=5)

    def guardar():
        nombre = entrada_nombre.get()
        telefono = entrada_telefono.get()
        fecha = entrada_fecha.get()
        observaciones = entrada_observaciones.get()

        resultado = guardar_paciente(
            nombre, telefono, fecha, observaciones
        )

        if resultado:
            messagebox.showinfo(
                "Registro exitoso",
                "El paciente se registró correctamente."
            )
            ventana_paciente.destroy()
        else:
            messagebox.showerror(
                "Error",
                "No se pudo registrar el paciente. "
                "Revisa los datos ingresados."
            )

    tk.Button(
        ventana_paciente,
        text="Guardar paciente",
        width=20,
        command=guardar
    ).pack(pady=20)



def registrar_dentista():
    ventana_dentista = tk.Toplevel(ventana)
    ventana_dentista.title("Registrar dentista")
    ventana_dentista.geometry("400x250")
    ventana_dentista.resizable(False, False)

    tk.Label(
        ventana_dentista,
        text="REGISTRO DE DENTISTA",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    tk.Label(
        ventana_dentista,
        text="Nombre completo del dentista:"
    ).pack()

    entrada_nombre = tk.Entry(
        ventana_dentista,
        width=40
    )
    entrada_nombre.pack(pady=10)

    def guardar():
        nombre = entrada_nombre.get()

        resultado = guardar_dentista(nombre)

        if resultado:
            messagebox.showinfo(
                "Registro exitoso",
                "El dentista se registró correctamente."
            )
            ventana_dentista.destroy()
        else:
            messagebox.showerror(
                "Error",
                "No se pudo registrar el dentista. "
                "Verifica el nombre."
            )

    tk.Button(
        ventana_dentista,
        text="Guardar dentista",
        width=20,
        command=guardar
    ).pack(pady=20)




def programar_cita():
    ventana_cita = tk.Toplevel(ventana)
    ventana_cita.title("Programar cita")
    ventana_cita.geometry("450x550")
    ventana_cita.resizable(False, False)

    tk.Label(
        ventana_cita,
        text="PROGRAMAR CITA",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    conexion = conectar()

    pacientes = conexion.execute(
        "SELECT id_paciente, nombre FROM PACIENTE ORDER BY nombre"
    ).fetchall()

    dentistas = conexion.execute(
        "SELECT id_dentista, nombre FROM DENTISTA ORDER BY nombre"
    ).fetchall()

    conexion.close()

    tk.Label(ventana_cita, text="Selecciona al paciente:").pack()

    lista_pacientes = ttk.Combobox(
        ventana_cita,
        width=40,
        state="readonly",
        values=[
            f"{paciente[0]} - {paciente[1]}"
            for paciente in pacientes
        ]
    )
    lista_pacientes.pack(pady=5)

    tk.Label(ventana_cita, text="Selecciona al dentista:").pack()

    lista_dentistas = ttk.Combobox(
        ventana_cita,
        width=40,
        state="readonly",
        values=[
            f"{dentista[0]} - {dentista[1]}"
            for dentista in dentistas
        ]
    )
    lista_dentistas.pack(pady=5)

    tk.Label(
        ventana_cita,
        text="Fecha (AAAA-MM-DD):"
    ).pack()

    entrada_fecha = tk.Entry(ventana_cita, width=30)
    entrada_fecha.pack(pady=5)

    tk.Label(
        ventana_cita,
        text="Hora (HH:MM):"
    ).pack()

    entrada_hora = tk.Entry(ventana_cita, width=30)
    entrada_hora.pack(pady=5)

    tk.Label(
        ventana_cita,
        text="Duración en minutos:"
    ).pack()

    entrada_duracion = tk.Entry(ventana_cita, width=30)
    entrada_duracion.pack(pady=5)

    tk.Label(ventana_cita, text="Motivo de la cita:").pack()

    entrada_motivo = tk.Entry(ventana_cita, width=30)
    entrada_motivo.pack(pady=5)

    def guardar():
        if not lista_pacientes.get() or not lista_dentistas.get():
            messagebox.showerror(
                "Error",
                "Selecciona un paciente y un dentista."
            )
            return

        try:

            id_paciente = int(lista_pacientes.get().split(" - ")[0])
            id_dentista = int(lista_dentistas.get().split(" - ")[0])

            exito, mensaje = programar_cita_db(
                id_paciente,
                id_dentista,
                entrada_fecha.get(),
                entrada_hora.get(),
                entrada_duracion.get(),
                entrada_motivo.get()
            )

            if exito:
                messagebox.showinfo(
                    "Cita programada",
                    mensaje
                )
                ventana_cita.destroy()
            else:
                messagebox.showerror(
                    "Error al programar cita",
                    mensaje
                )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Verifica los datos ingresados."
            )
            
    tk.Button(
        ventana_cita,
        text="Guardar cita",
        width=20,
        command=guardar
    ).pack(pady=20)


def consultar_citas():
    ventana_citas = tk.Toplevel(ventana)
    ventana_citas.title("Consultar citas")
    ventana_citas.geometry("1000x450")

    titulo = tk.Label(
        ventana_citas,
        text="LISTA DE CITAS REGISTRADAS",
        font=("Arial", 16, "bold")
    )
    titulo.pack(pady=15)

    marco_tabla = tk.Frame(ventana_citas)
    marco_tabla.pack(fill="both", expand=True, padx=10, pady=10)

    columnas = (
        "id", "paciente", "dentista", "fecha",
        "hora", "duracion", "motivo", "estado"
    )

    tabla = ttk.Treeview(
        marco_tabla,
        columns=columnas,
        show="headings"
    )

    tabla.heading("id", text="ID")
    tabla.heading("paciente", text="Paciente")
    tabla.heading("dentista", text="Dentista")
    tabla.heading("fecha", text="Fecha")
    tabla.heading("hora", text="Hora")
    tabla.heading("duracion", text="Duración")
    tabla.heading("motivo", text="Motivo")
    tabla.heading("estado", text="Estado")

    tabla.column("id", width=40)
    tabla.column("paciente", width=140)
    tabla.column("dentista", width=140)
    tabla.column("fecha", width=90)
    tabla.column("hora", width=70)
    tabla.column("duracion", width=80)
    tabla.column("motivo", width=160)
    tabla.column("estado", width=100)

    desplazamiento = ttk.Scrollbar(
        marco_tabla,
        orient="vertical",
        command=tabla.yview
    )

    tabla.configure(yscrollcommand=desplazamiento.set)

    tabla.pack(side="left", fill="both", expand=True)
    desplazamiento.pack(side="right", fill="y")

    try:
        conexion = conectar()

        registros = conexion.execute("""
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
        """).fetchall()

        conexion.close()

        for cita in registros:
            tabla.insert("", "end", values=cita)

        if not registros:
            messagebox.showinfo(
                "Consultar citas",
                "No hay citas registradas."
            )

    except Exception as error:
        messagebox.showerror(
            "Error",
            f"No se pudieron consultar las citas:\n{error}"
        )


boton_paciente = tk.Button(
    marco_menu,
    text="Registrar paciente",
    width=30,
    height=2,
    command=registrar_paciente
)
boton_paciente.pack(pady=7)


boton_dentista = tk.Button(
    marco_menu,
    text="Registrar dentista",
    width=30,
    height=2,
    command=registrar_dentista
)
boton_dentista.pack(pady=7)


boton_cita = tk.Button(
    marco_menu,
    text="Programar cita",
    width=30,
    height=2,
    command=programar_cita
)
boton_cita.pack(pady=7)


boton_consultar = tk.Button(
    marco_menu,
    text="Consultar citas",
    width=30,
    height=2,
    command=consultar_citas
)
boton_consultar.pack(pady=7)


# =====================================
# BOTÓN SALIR
# =====================================

boton_salir = tk.Button(
    ventana,
    text="Salir",
    width=15,
    command=ventana.destroy
)
boton_salir.pack(pady=15)


# =====================================
# INICIAR INTERFAZ
# =====================================

ventana.mainloop()