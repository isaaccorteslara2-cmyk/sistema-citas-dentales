PRAGMA foreign_keys = ON;

-- =====================================
-- TABLA: PACIENTE
-- =====================================

CREATE TABLE IF NOT EXISTS PACIENTE (
    id_paciente INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
        CHECK (length(nombre) <= 100),
    telefono TEXT NOT NULL
        CHECK (length(telefono) <= 20),
    fecha_nacimiento TEXT NOT NULL,
    observaciones TEXT
);

-- =====================================
-- TABLA: DENTISTA
-- =====================================

CREATE TABLE IF NOT EXISTS DENTISTA (
    id_dentista INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
        CHECK (length(nombre) <= 100)
);

-- =====================================
-- TABLA: ESTADO_CITA
-- =====================================

CREATE TABLE IF NOT EXISTS ESTADO_CITA (
    id_estado INTEGER PRIMARY KEY,
    nombre_estado TEXT NOT NULL UNIQUE
        CHECK (length(nombre_estado) <= 20)
);

-- =====================================
-- TABLA: CITA
-- =====================================

CREATE TABLE IF NOT EXISTS CITA (
    id_cita INTEGER PRIMARY KEY,
    id_paciente INTEGER NOT NULL,
    id_dentista INTEGER NOT NULL,
    id_estado INTEGER NOT NULL,
    fecha TEXT NOT NULL,
    hora_inicio TEXT NOT NULL,
    duracion INTEGER NOT NULL
        CHECK (duracion > 0),
    motivo TEXT NOT NULL
        CHECK (length(motivo) <= 200),

    FOREIGN KEY (id_paciente)
        REFERENCES PACIENTE(id_paciente),

    FOREIGN KEY (id_dentista)
        REFERENCES DENTISTA(id_dentista),

    FOREIGN KEY (id_estado)
        REFERENCES ESTADO_CITA(id_estado)
);