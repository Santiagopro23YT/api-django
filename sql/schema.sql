-- Esquema relacional de la API de Gestión Académica (PostgreSQL 16)
-- Alineado con los modelos ORM de api/models.py y las migraciones de Django.

CREATE TABLE IF NOT EXISTS profesores (
    id BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    documento VARCHAR(30) NOT NULL UNIQUE,
    edad INTEGER NOT NULL CHECK (edad > 0),
    profesion VARCHAR(120) NOT NULL,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    especialidad VARCHAR(120) NOT NULL,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS aprendices (
    id BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    documento VARCHAR(30) NOT NULL UNIQUE,
    edad INTEGER NOT NULL CHECK (edad > 0),
    contacto VARCHAR(120) NOT NULL,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS cursos (
    id BIGSERIAL PRIMARY KEY,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT NOT NULL,
    duracion_horas INTEGER NOT NULL CHECK (duracion_horas > 0),
    modalidad VARCHAR(40) NOT NULL CHECK (
        modalidad IN ('Formación titulada', 'Formación complementaria')
    ),
    profesor_id BIGINT NOT NULL REFERENCES profesores (id) ON DELETE RESTRICT,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS inscripciones (
    id BIGSERIAL PRIMARY KEY,
    aprendiz_id BIGINT NOT NULL REFERENCES aprendices (id) ON DELETE RESTRICT,
    curso_id BIGINT NOT NULL REFERENCES cursos (id) ON DELETE RESTRICT,
    fecha DATE NOT NULL DEFAULT CURRENT_DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'Activa' CHECK (
        estado IN ('Activa', 'Retirada', 'Finalizada')
    ),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_inscripcion_aprendiz_curso UNIQUE (aprendiz_id, curso_id)
);

CREATE TABLE IF NOT EXISTS calificaciones (
    id BIGSERIAL PRIMARY KEY,
    inscripcion_id BIGINT NOT NULL REFERENCES inscripciones (id) ON DELETE CASCADE,
    valor NUMERIC(3, 2) NOT NULL CHECK (valor >= 0.00 AND valor <= 5.00),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cursos_profesor_id ON cursos (profesor_id);
CREATE INDEX IF NOT EXISTS idx_inscripciones_aprendiz_id ON inscripciones (aprendiz_id);
CREATE INDEX IF NOT EXISTS idx_inscripciones_curso_id ON inscripciones (curso_id);
CREATE INDEX IF NOT EXISTS idx_calificaciones_inscripcion_id ON calificaciones (inscripcion_id);
