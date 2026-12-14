import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

import servicios
# =====================================
# VENTANA PRINCIPAL
# =====================================

def iniciar_interfaz():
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

            exito, mensaje = servicios.registrar_paciente(
                nombre,
                telefono,
                fecha,
                observaciones
            )

            if exito:
                messagebox.showinfo(
                    "Registro exitoso",
                    mensaje
                )
                ventana_paciente.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    mensaje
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

            exito, mensaje = servicios.registrar_dentista(nombre)

            if exito:
                messagebox.showinfo(
                    "Registro exitoso",
                    mensaje
                )
                ventana_dentista.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    mensaje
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

        pacientes = servicios.consultar_pacientes()
        dentistas = servicios.consultar_dentistas()

        if not pacientes:
            messagebox.showwarning(
                "Sin pacientes",
                "Primero debes registrar al menos un paciente."
            )
            ventana_cita.destroy()
            return

        if not dentistas:
            messagebox.showwarning(
                "Sin dentistas",
                "Primero debes registrar al menos un dentista."
            )
            ventana_cita.destroy()
            return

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
                id_paciente = int(
                    lista_pacientes.get().split(" - ")[0]
                )

                id_dentista = int(
                    lista_dentistas.get().split(" - ")[0]
                )

                exito, mensaje = servicios.programar_cita(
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



    def consultar_pacientes_gui():
        ventana_pacientes = tk.Toplevel(ventana)
        ventana_pacientes.title("Consultar pacientes")
        ventana_pacientes.geometry("850x450")
        ventana_pacientes.resizable(False, False)

        tk.Label(
            ventana_pacientes,
            text="CONSULTA DE PACIENTES",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        marco_busqueda = tk.Frame(ventana_pacientes)
        marco_busqueda.pack(pady=10)

        tk.Label(
            marco_busqueda,
            text="Buscar por nombre o teléfono:"
        ).pack(side="left", padx=5)

        entrada_busqueda = tk.Entry(marco_busqueda, width=30)
        entrada_busqueda.pack(side="left", padx=5)

        marco_tabla = tk.Frame(ventana_pacientes)
        marco_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        columnas = (
            "id", "nombre", "telefono", "fecha", "observaciones"
        )

        tabla = ttk.Treeview(
            marco_tabla,
            columns=columnas,
            show="headings"
        )

        tabla.heading("id", text="ID")
        tabla.heading("nombre", text="Nombre")
        tabla.heading("telefono", text="Teléfono")
        tabla.heading("fecha", text="Fecha de nacimiento")
        tabla.heading("observaciones", text="Observaciones")

        tabla.column("id", width=40)
        tabla.column("nombre", width=160)
        tabla.column("telefono", width=110)
        tabla.column("fecha", width=130)
        tabla.column("observaciones", width=300)

        tabla.pack(side="left", fill="both", expand=True)

        def buscar():
            for elemento in tabla.get_children():
                tabla.delete(elemento)

            pacientes = servicios.consultar_pacientes(
                entrada_busqueda.get()
            )

            for paciente in pacientes:
                tabla.insert("", "end", values=paciente)

            if not pacientes:
                messagebox.showinfo(
                    "Búsqueda",
                    "No se encontraron pacientes."
                )

        tk.Button(
            marco_busqueda,
            text="Buscar",
            command=buscar
        ).pack(side="left", padx=5)

        tk.Button(
            ventana_pacientes,
            text="Mostrar todos",
            width=20,
            command=lambda: (
                entrada_busqueda.delete(0, tk.END),
                buscar()
            )
        ).pack(pady=10)

        buscar()



    def consultar_citas():
        ventana_citas = tk.Toplevel(ventana)
        ventana_citas.title("Consultar citas")
        ventana_citas.geometry("1000x550")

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


        def cargar_citas():
            for elemento in tabla.get_children():
                tabla.delete(elemento)

            try:
                registros = servicios.consultar_citas()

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




        marco_estado = tk.Frame(ventana_citas)
        marco_estado.pack(pady=15)

        tk.Label(
            marco_estado,
            text="Nuevo estado:"
        ).pack(side="left", padx=5)

        lista_estados = ttk.Combobox(
            marco_estado,
            width=20,
            state="readonly",
            values=(
        "Confirmada",
        "Cancelada",
        "Atendida",
        "Inasistencia"
    )
        )
        lista_estados.pack(side="left", padx=5)

        def actualizar_estado():
            seleccion = tabla.selection()

            if not seleccion:
                messagebox.showwarning(
                    "Seleccionar cita",
                    "Selecciona una cita de la tabla."
                )
                return

            nuevo_estado = lista_estados.get()

            if not nuevo_estado:
                messagebox.showwarning(
                    "Seleccionar estado",
                    "Selecciona el nuevo estado de la cita."
                )
                return

            confirmar = messagebox.askyesno(
                "Confirmar cambio",
                f"¿Deseas cambiar el estado de la cita a {nuevo_estado}?"
            )

            if not confirmar:
                return

            datos_cita = tabla.item(seleccion[0], "values")
            id_cita = int(datos_cita[0])

            exito, mensaje = servicios.cambiar_estado_cita(
                id_cita,
                nuevo_estado
            )

            if exito:
                messagebox.showinfo(
                    "Estado actualizado",
                    mensaje
                )
                cargar_citas()
            else:
                messagebox.showerror(
                    "Error",
                    mensaje
                )

        tk.Button(
            marco_estado,
            text="Cambiar estado",
            width=20,
            command=actualizar_estado
        ).pack(side="left", padx=10)

        cargar_citas()


    def consultar_agenda_dentista_gui():
        ventana_agenda = tk.Toplevel(ventana)
        ventana_agenda.title("Agenda diaria por dentista")
        ventana_agenda.geometry("850x450")
        ventana_agenda.resizable(False, False)

        tk.Label(
            ventana_agenda,
            text="CONSULTA DE AGENDA DIARIA",
            font=("Arial", 16, "bold")
        ).pack(pady=15)




        dentistas = servicios.consultar_dentistas()

        if not dentistas:
            messagebox.showwarning(
                "Sin dentistas",
                "Primero debes registrar al menos un dentista."
            )
            ventana_agenda.destroy()
            return




        tk.Label(
            ventana_agenda,
            text="Selecciona al dentista:"
        ).pack()

        lista_dentistas = ttk.Combobox(
            ventana_agenda,
            width=40,
            state="readonly",
            values=[
                f"{dentista[0]} - {dentista[1]}"
                for dentista in dentistas
            ]
        )
        lista_dentistas.pack(pady=5)

        tk.Label(
            ventana_agenda,
            text="Fecha (AAAA-MM-DD):"
        ).pack()

        entrada_fecha = tk.Entry(ventana_agenda, width=30)
        entrada_fecha.pack(pady=5)

        columnas = (
            "id", "paciente", "hora", "duracion", "motivo", "estado"
        )

        tabla = ttk.Treeview(
            ventana_agenda,
            columns=columnas,
            show="headings",
            height=10
        )

        encabezados = {
            "id": "ID",
            "paciente": "Paciente",
            "hora": "Hora",
            "duracion": "Duración",
            "motivo": "Motivo",
            "estado": "Estado"
        }

        anchos = {
            "id": 40,
            "paciente": 180,
            "hora": 80,
            "duracion": 90,
            "motivo": 200,
            "estado": 110
        }

        for columna in columnas:
            tabla.heading(columna, text=encabezados[columna])
            tabla.column(columna, width=anchos[columna])

        tabla.pack(padx=10, pady=10, fill="both", expand=True)

        def buscar_agenda():
            if not lista_dentistas.get():
                messagebox.showwarning(
                    "Seleccionar dentista",
                    "Selecciona un dentista."
                )
                return

            id_dentista = int(lista_dentistas.get().split(" - ")[0])
            fecha = entrada_fecha.get().strip()

            exito, resultado = servicios.consultar_agenda_dentista(
                id_dentista, fecha
            )

            for elemento in tabla.get_children():
                tabla.delete(elemento)

            if not exito:
                messagebox.showerror("Error", resultado)
                return

            for cita in resultado["citas"]:
                tabla.insert("", "end", values=cita)

            if not resultado["citas"]:
                messagebox.showinfo(
                    "Agenda diaria",
                    "No hay citas registradas para ese dentista en esa fecha."
                )

        tk.Button(
            ventana_agenda,
            text="Consultar agenda",
            width=20,
            command=buscar_agenda
        ).pack(pady=10)


    boton_paciente = tk.Button(
        marco_menu,
        text="Registrar paciente",
        width=30,
        height=2,
        command=registrar_paciente
    )
    boton_paciente.pack(pady=7)


    boton_agenda = tk.Button(
        marco_menu,
        text="Consultar agenda diaria",
        width=30,
        height=2,
        command=consultar_agenda_dentista_gui
    )
    boton_agenda.pack(pady=7)


    boton_consultar_pacientes = tk.Button(
        marco_menu,
        text="Consultar pacientes",
        width=30,
        height=2,
        command=consultar_pacientes_gui
    )
    boton_consultar_pacientes.pack(pady=7)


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