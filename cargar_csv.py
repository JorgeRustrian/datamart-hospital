

# Parámetros de conexión a tu contenedor PostgreSQL
import psycopg2
import csv
from datetime import datetime


conn = psycopg2.connect(
    host="localhost",
    port="5432",
    database="datamart",
    user="admin",
    password="admin123"
)
cursor = conn.cursor()


def cargar_dim_tiempo():
    with open("visitas.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        fechas_unicas = set()

        for row in reader:
            fecha_str = row["fecha"]
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
            fechas_unicas.add(fecha)

        for fecha in fechas_unicas:
            cursor.execute("""
                INSERT INTO hospital.dim_fecha (fecha, dia, mes, anio)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (fecha) DO NOTHING;
            """, (
                fecha,
                fecha.day,
                fecha.month,
                fecha.year
            ))
    print("✅ dim_fecha cargada")


def cargar_dim_paciente():
    with open("visitas.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        pacientes_vistos = set()

        for row in reader:
            nombre = row["nombre_paciente"]
            edad = int(row["edad"])
            genero = row["genero"]

            if nombre not in pacientes_vistos:
                cursor.execute("""
                    INSERT INTO hospital.dim_paciente (nombre, edad, genero)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (nombre) DO NOTHING;
                """, (nombre, edad, genero))
                pacientes_vistos.add(nombre)
    print("✅ dim_paciente cargada")


def cargar_dim_doctor():
    with open("visitas.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        doctores_vistos = set()

        for row in reader:
            nombre = row["nombre_doctor"]
            especialidad = row["especialidad"]

            if nombre not in doctores_vistos:
                cursor.execute("""
                    INSERT INTO hospital.dim_doctor (nombre, especialidad)
                    VALUES (%s, %s)
                    ON CONFLICT (nombre) DO NOTHING;
                """, (nombre, especialidad))
                doctores_vistos.add(nombre)
    print("✅ dim_doctor cargada")

def cargar_dim_departamento():
    with open("visitas.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        deptos_vistos = set()

        for row in reader:
            depto = row["departamento"]

            if depto not in deptos_vistos:
                cursor.execute("""
                    INSERT INTO hospital.dim_departamento (nombre)
                    VALUES (%s)
                    ON CONFLICT (nombre) DO NOTHING;
                """, (depto,))
                deptos_vistos.add(depto)
    print("✅ dim_departamento cargada")


def cargar_hechos_visitas():
    with open("visitas.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            
            cursor.execute("SELECT id_paciente FROM hospital.dim_paciente WHERE nombre=%s", (row["nombre_paciente"],))
            id_paciente = cursor.fetchone()[0]

            cursor.execute("SELECT id_doctor FROM hospital.dim_doctor WHERE nombre=%s", (row["nombre_doctor"],))
            id_doctor = cursor.fetchone()[0]

            cursor.execute("SELECT id_departamento FROM hospital.dim_departamento WHERE nombre=%s", (row["departamento"],))
            id_departamento = cursor.fetchone()[0]

            cursor.execute("SELECT id_fecha FROM hospital.dim_fecha WHERE fecha=%s", (row["fecha"],))
            id_fecha = cursor.fetchone()[0]

            # Insertar en tabla de hechos
            cursor.execute("""
                INSERT INTO hospital.hecho_visita (id_visita, id_paciente, id_doctor, id_departamento, id_fecha, motivo_consulta, costo, duracion_minutos)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id_visita) DO NOTHING;
            """, (
                int(row["id_visita"]),
                id_paciente,
                id_doctor,
                id_departamento,
                id_fecha,
                row["motivo_consulta"],
                float(row["costo"]),
                int(row["duracion_minutos"])
            ))
    print("✅ hecho_visita cargada")


if __name__ == "__main__":
    cargar_dim_tiempo()
    cargar_dim_paciente()
    cargar_dim_doctor()
    cargar_dim_departamento()
    cargar_hechos_visitas()

    conn.commit()
    cursor.close()
    conn.close()
    print("🎯 Datamart cargado completamente")
