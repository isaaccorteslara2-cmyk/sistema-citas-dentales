# Sistema de Citas Dentales

## Descripción del proyecto

Sistema de escritorio para administrar las citas de un consultorio dental. Permite registrar pacientes y dentistas, programar citas, consultar citas registradas, cambiar su estado y consultar la agenda diaria por dentista.

## Tecnologías utilizadas

- Python 3.10 o superior.
- SQLite para el almacenamiento de información.
- Tkinter para la interfaz gráfica.
- Git y GitHub para el control de versiones.

## Estructura del proyecto

```text
sistema-citas-dentales/
├── app/
│   ├── main.py
│   ├── interfaz.py
│   ├── servicios.py
│   └── datos.py
├── db/
│   ├── schema.sql
│   └── seed.sql
├── docs/
│   └── capturas/
├── requirements.txt
└── README.md
```

## Requisitos para ejecutar

- Tener instalado Python 3.10 o superior.
- Contar con soporte para Tkinter.
- No se requieren bibliotecas externas.

## Instrucciones de ejecución

Antes de ejecutar el sistema, se puede comprobar la versión de Python instalada mediante el siguiente comando:

```powershell
python --version
```

Se requiere Python 3.10 o superior.
1. Descargar o clonar el repositorio.
2. Abrir una terminal en la carpeta principal del proyecto.
3. Ejecutar:

```powershell
python .\app\main.py
```

La base de datos SQLite se crea automáticamente al iniciar el sistema.

## Funcionalidades principales

1. Registro de pacientes.
2. Registro de dentistas.
3. Programación de citas.
4. Consulta de pacientes y citas.
5. Cambio de estado de las citas.
6. Consulta de agenda diaria por dentista.

## Reglas de negocio

- No se permite programar dos citas que se empalmen para el mismo dentista.
- El horario de atención es de lunes a sábado, de 09:00 a 19:00 horas.
- No se permiten citas los domingos.
- Las citas canceladas no bloquean la disponibilidad del dentista.

## Base de datos

El sistema utiliza SQLite y cuenta con cuatro entidades:

- PACIENTE
- DENTISTA
- ESTADO_CITA
- CITA

El esquema de la base de datos se encuentra en `db/schema.sql` y los datos iniciales de prueba en `db/seed.sql`.
