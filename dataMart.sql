-- Tabla de Dimensión: Paciente
CREATE TABLE dim_paciente (
    id_paciente SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    edad INT,
    genero VARCHAR(10),
    direccion VARCHAR(150)
);

-- Tabla de Dimensión: Doctor
CREATE TABLE dim_doctor (
    id_doctor SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    especialidad VARCHAR(100)
);

-- Tabla de Dimensión: Tiempo
CREATE TABLE dim_tiempo (
    id_tiempo SERIAL PRIMARY KEY,
    fecha DATE,
    dia INT,
    mes INT,
    anio INT,
    dia_semana VARCHAR(20)
);

-- Tabla de Dimensión: Departamento
CREATE TABLE dim_departamento (
    id_departamento SERIAL PRIMARY KEY,
    nombre_departamento VARCHAR(100)
);

-- Tabla de Hechos: Visitas
CREATE TABLE hechos_visitas (
    id_visita SERIAL PRIMARY KEY,
    id_paciente INT REFERENCES dim_paciente(id_paciente),
    id_doctor INT REFERENCES dim_doctor(id_doctor),
    id_tiempo INT REFERENCES dim_tiempo(id_tiempo),
    id_departamento INT REFERENCES dim_departamento(id_departamento),
    motivo_consulta VARCHAR(200),
    costo NUMERIC(10,2),
    duracion_minutos INT
);
