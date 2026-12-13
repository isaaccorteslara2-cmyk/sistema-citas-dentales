-- =====================================
-- DATOS DE PRUEBA: PACIENTES
-- =====================================

INSERT OR IGNORE INTO PACIENTE
(id_paciente, nombre, telefono, fecha_nacimiento, observaciones)
VALUES
(1, 'Carlos Ramírez', '5512345678', '1995-04-12', 'Paciente nuevo'),
(2, 'María González', '5523456789', '1988-09-20', 'Requiere revisión'),
(3, 'Luis Hernández', '5534567890', '2000-01-15', 'Sin observaciones'),
(4, 'Ana Martínez', '5545678901', '1992-06-08', 'Paciente frecuente'),
(5, 'Jorge Torres', '5556789012', '1985-11-25', 'Revisión general'),
(6, 'Sofía Ramírez', '5567890123', '1998-03-17', 'Limpieza dental'),
(7, 'Daniel López', '5578901234', '1990-07-22', 'Revisión periódica'),
(8, 'Valeria Sánchez', '5589012345', '2002-12-05', 'Primera consulta');


-- =====================================
-- DATOS DE PRUEBA: DENTISTAS
-- =====================================

INSERT OR IGNORE INTO DENTISTA
(id_dentista, nombre)
VALUES
(1, 'Dr. Juan Pérez'),
(2, 'Dra. María López');


-- =====================================
-- DATOS DE PRUEBA: ESTADOS DE CITA
-- =====================================

INSERT OR IGNORE INTO ESTADO_CITA
(id_estado, nombre_estado)
VALUES
(1, 'Agendada'),
(2, 'Confirmada'),
(3, 'Atendida'),
(4, 'Cancelada'),
(5, 'Inasistencia');


-- =====================================
-- DATOS DE PRUEBA: CITAS
-- =====================================

INSERT OR IGNORE INTO CITA
(id_cita, id_paciente, id_dentista, id_estado,
 fecha, hora_inicio, duracion, motivo)
VALUES
(1, 1, 1, 1, '2026-12-14', '09:00', 60, 'Limpieza dental'),
(2, 2, 1, 2, '2026-12-14', '10:30', 45, 'Revisión dental'),
(3, 3, 2, 1, '2026-12-14', '09:30', 60, 'Consulta general'),
(4, 4, 2, 3, '2026-12-14', '11:00', 30, 'Revisión de rutina'),
(5, 5, 1, 4, '2026-12-14', '09:00', 30, 'Cita cancelada'),
(6, 6, 1, 1, '2026-12-14', '13:00', 45, 'Limpieza dental'),
(7, 7, 2, 2, '2026-12-14', '13:30', 60, 'Revisión periódica'),
(8, 8, 2, 1, '2026-12-14', '15:00', 30, 'Primera consulta');