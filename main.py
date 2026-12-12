
from pacientes import registrar_paciente
from dentistas import registrar_dentista
from citas import programar_cita, consultar_citas


def mostrar_menu():
    """
    Muestra las opciones principales del sistema.
    """
    while True:
        print("\n================================")
        print(" SISTEMA DE CITAS DENTALES")
        print("================================")
        print("1. Registrar paciente")
        print("2. Registrar dentista")
        print("3. Programar cita")
        print("4. Consultar citas")
        print("5. Salir")
        print("================================")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            print("\n--- REGISTRO DE PACIENTE ---")
            nombre = input("Nombre completo: ")
            telefono = input("Teléfono: ")
            fecha = input("Fecha de nacimiento (AAAA-MM-DD): ")
            observaciones = input("Observaciones: ")

            registrar_paciente(
                nombre, telefono, fecha, observaciones
            )

        elif opcion == "2":
            print("\n--- REGISTRO DE DENTISTA ---")
            nombre = input("Nombre completo del dentista: ")
            registrar_dentista(nombre)

        elif opcion == "3":
            print("\n--- PROGRAMAR CITA ---")
            try:
                id_paciente = int(input("ID del paciente: "))
                id_dentista = int(input("ID del dentista: "))
                fecha = input("Fecha (AAAA-MM-DD): ")
                hora = input("Hora (HH:MM): ")
                duracion = int(input("Duración en minutos: "))
                motivo = input("Motivo de la cita: ")

                programar_cita(
                    id_paciente,
                    id_dentista,
                    fecha,
                    hora,
                    duracion,
                    motivo
                )

            except ValueError:
                print(
                    "Error: introduce números válidos "
                    "para los ID y la duración."
                )

        elif opcion == "4":
            consultar_citas()

        elif opcion == "5":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción no válida. Intenta nuevamente.")


if __name__ == "__main__":
    mostrar_menu()
