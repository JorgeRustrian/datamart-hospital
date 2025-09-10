-- Crear esquema para organizar
CREATE SCHEMA IF NOT EXISTS hospital;

-- Tabla de dimensión Paciente
CREATE TABLE hospital.dim_paciente (
    id_paciente SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    edad INT,
    genero VARCHAR(10)
);

-- Tabla de dimensión Doctor
CREATE TABLE hospital.dim_doctor (
    id_doctor SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    especialidad VARCHAR(100)
);

-- Tabla de dimensión Departamento
CREATE TABLE hospital.dim_departamento (
    id_departamento SERIAL PRIMARY KEY,
    nombre VARCHAR(100)
);

-- Tabla de dimensión Fecha
CREATE TABLE hospital.dim_fecha (
    id_fecha SERIAL PRIMARY KEY,
    fecha DATE,
    anio INT,
    mes INT,
    dia INT
);

-- Tabla de Hechos (Visitas)
CREATE TABLE hospital.hecho_visita (
    id_visita INT PRIMARY KEY,
    id_paciente INT REFERENCES hospital.dim_paciente(id_paciente),
    id_doctor INT REFERENCES hospital.dim_doctor(id_doctor),
    id_departamento INT REFERENCES hospital.dim_departamento(id_departamento),
    id_fecha INT REFERENCES hospital.dim_fecha(id_fecha),
    motivo_consulta VARCHAR(255),
    costo NUMERIC(10,2),
    duracion_minutos INT
);
