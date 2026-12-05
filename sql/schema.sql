-- Esquema relacional de la API de Gestión Académica (PostgreSQL 16)
-- Alineado con los modelos ORM de api/models.py y las migraciones de Django.

CREATE TABLE IF NOT EXISTS profesores (
    id_profesores BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    documento VARCHAR(30) NOT NULL UNIQUE,
    edad INTEGER NOT NULL CHECK (edad > 0),
    profesion VARCHAR(120) NOT NULL,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    especialidad VARCHAR(120) NOT NULL,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS aprendices (
    id_aprendices BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    documento VARCHAR(30) NOT NULL UNIQUE,
    edad INTEGER NOT NULL CHECK (edad > 0),
    contacto VARCHAR(120) NOT NULL,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS cursos (
    id_cursos BIGSERIAL PRIMARY KEY,
    id_profesores BIGINT NOT NULL REFERENCES profesores (id_profesores) ON DELETE RESTRICT,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT NOT NULL,
    duracion_horas INTEGER NOT NULL CHECK (duracion_horas > 0),
    modalidad VARCHAR(40) NOT NULL CHECK (
        modalidad IN ('Formación titulada', 'Formación complementaria')
    ),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS inscripciones (
    id_inscripciones BIGSERIAL PRIMARY KEY,
    id_aprendices BIGINT NOT NULL REFERENCES aprendices (id_aprendices) ON DELETE RESTRICT,
    id_cursos BIGINT NOT NULL REFERENCES cursos (id_cursos) ON DELETE RESTRICT,
    fecha DATE NOT NULL DEFAULT CURRENT_DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'Activa' CHECK (
        estado IN ('Activa', 'Retirada', 'Finalizada')
    ),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_inscripcion_aprendiz_curso UNIQUE (id_aprendices, id_cursos)
);

CREATE TABLE IF NOT EXISTS calificaciones (
    id_calificaciones BIGSERIAL PRIMARY KEY,
    id_inscripciones BIGINT NOT NULL REFERENCES inscripciones (id_inscripciones) ON DELETE CASCADE,
    valor NUMERIC(3, 2) NOT NULL CHECK (valor >= 0.00 AND valor <= 5.00),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cursos_id_profesores ON cursos (id_profesores);
CREATE INDEX IF NOT EXISTS idx_inscripciones_id_aprendices ON inscripciones (id_aprendices);
CREATE INDEX IF NOT EXISTS idx_inscripciones_id_cursos ON inscripciones (id_cursos);
CREATE INDEX IF NOT EXISTS idx_calificaciones_id_inscripciones ON calificaciones (id_inscripciones);
