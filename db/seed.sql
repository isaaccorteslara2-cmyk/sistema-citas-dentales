-- =====================================
-- DATOS DE PRUEBA: PACIENTE
-- =====================================

INSERT OR IGNORE INTO PACIENTE
(id_paciente, nombre, telefono, fecha_nacimiento, observaciones)
VALUES
(1, 'Carlos Ramirez', '5512345678', '1995-04-12', 'Paciente nuevo'),
(2, 'Maria Gonzalez', '5523456789', '1988-09-20', 'Requiere revisión'),
(3, 'Luis Hernandez', '5534567890', '2000-01-15', 'Sin observaciones'),
(4, 'Ana Martinez', '5545678901', '1992-06-08', 'Paciente frecuente'),
(5, 'Jorge Torres', '5556789012', '1985-11-25', 'Revisión general');


-- =====================================
-- DATOS DE PRUEBA: DENTISTA
-- =====================================

INSERT OR IGNORE INTO DENTISTA
(id_dentista, nombre)
VALUES
(1, 'Dr. Juan Perez'),
(2, 'Dra. Maria Lopez');


-- =====================================
-- DATOS DE PRUEBA: ESTADO_CITA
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
-- DATOS DE PRUEBA: CITA
-- =====================================

INSERT OR IGNORE INTO CITA
(id_cita, id_paciente, id_dentista, id_estado,
 fecha, hora_inicio, duracion, motivo)
VALUES
(1, 1, 1, 1, '2026-12-14', '09:00', 60, 'Limpieza dental'),
(2, 2, 1, 2, '2026-12-14', '10:30', 45, 'Revision dental'),
(3, 3, 2, 1, '2026-12-14', '09:30', 60, 'Consulta general'),
(4, 4, 2, 3, '2026-12-14', '11:00', 30, 'Revision de rutina'),
(5, 5, 1, 4, '2026-12-14', '09:00', 30, 'Cita cancelada');