# Documentación del Datamart – Hospital

## 1. Introducción
Este proyecto consiste en la creación de un **datamart** para registrar y analizar las visitas de pacientes a un hospital.  
El datamart está diseñado con **diagrama estrella**, donde la tabla de hechos central (`hecho_visita`) se relaciona con varias dimensiones: paciente, doctor, departamento y fecha.  

El objetivo es permitir consultas y reportes rápidos sobre:  
- Número de visitas por doctor, paciente o departamento  
- Costo y duración de consultas  
- Tendencias de visitas por fecha  

---

## 2. Construcción de la base de datos

Se utilizó **PostgreSQL**, con un esquema llamado `hospital`.  
Las tablas creadas son:

### 2.1 Dimensiones
- **dim_paciente**: `id_paciente` (PK), `nombre`, `edad`, `genero`  
- **dim_doctor**: `id_doctor` (PK), `nombre`, `especialidad`  
- **dim_departamento**: `id_departamento` (PK), `nombre`  
- **dim_fecha**: `id_fecha` (PK), `fecha`, `dia`, `mes`, `anio`  

### 2.2 Tabla de hechos
- **hecho_visita**: `id_visita` (PK), `id_paciente` (FK), `id_doctor` (FK), `id_departamento` (FK), `id_fecha` (FK), `motivo_consulta`, `costo`, `duracion_minutos`  

---

## 3. Diagrama Estrella

```text
                  ┌─────────────┐
                  │ dim_paciente│
                  │-------------│
                  │id_paciente  │
                  │nombre       │
                  │edad         │
                  │genero       │
                  └─────┬───────┘
                        │
                        │
┌─────────────┐   ┌─────▼───────┐   ┌──────────────┐
│dim_doctor   │   │hecho_visita │   │dim_departamento│
│-------------│   │-------------│   │---------------│
│id_doctor    │   │id_visita    │   │id_departamento│
│nombre       │   │id_paciente  │   │nombre         │
│especialidad │   │id_doctor    │   └───────────────┘
└─────────────┘   │id_departamento│
                  │id_fecha      │
                  │motivo_consulta│
                  │costo         │
                  │duracion_minutos│
                  └─────┬─────────┘
                        │
                        │
                  ┌─────▼───────┐
                  │ dim_fecha    │
                  │-------------│
                  │id_fecha      │
                  │fecha         │
                  │dia           │
                  │mes           │
                  │anio          │
                  └─────────────┘
```
## 4. Flujo de trabajo
-Se crea la base de datos en postgreSQL con el  archivo dataMart.sql  
-Se crea un schema de la base para amyor organizacion con el archivo schemaDataMart  
-Se crea un archivo con resgistros de prueba en el archivo visitas.csv  
-Se usa el archivo cargar_csv para cargar datos a cada una de las tablas, mediante una funcion especializada por cada tabla
