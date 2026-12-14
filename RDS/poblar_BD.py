from datetime import date
import os
import random
from dotenv import load_dotenv
from faker import Faker
from conectarse import conectarseBD

load_dotenv()

# ---------------------------------------------------------------------------
# CATÁLOGOS DE DATOS
# ---------------------------------------------------------------------------

INSTITUTOS = [
    ("IES Sierra de la Vega", "Sevilla", "Sevilla"),
    ("IES Almenara", "Dos Hermanas", "Sevilla"),
    ("IES Mar Mediterráneo", "Málaga", "Málaga"),
    ("IES Guadalquivir", "Córdoba", "Córdoba"),
    ("IES Los Olivos", "Granada", "Granada"),
]

ROLES = [
    ("Administrador", "Gestión completa del sistema y configuración."),
    ("Orientador", "Seguimiento de comunicaciones y acciones de convivencia."),
    ("Profesor", "Docente y colaborador en la prevención del acoso."),
    ("Alumno", "Estudiante participante en las encuestas."),
]

CATEGORIAS = [
    ("Acoso Verbal", "Insultos, burlas, motes ofensivos o amenazas verbales."),
    ("Ciberacoso", "Conductas de hostigamiento realizadas mediante medios digitales."),
    ("Exclusión Social", "Aislamiento intencionado o rechazo repetido dentro del grupo."),
    ("Acoso Físico", "Empujones, golpes o daños intencionados a pertenencias."),
    ("Intimidación", "Amenazas, coacciones o comportamientos destinados a generar miedo."),
]


# ---------------------------------------------------------------------------
# LÓGICA PRINCIPAL DE POBLACIÓN
# ---------------------------------------------------------------------------

def poblar_base_datos():
    fake = Faker("es_ES")
    Faker.seed()
    random.seed()

    cnx = None
    cursor = None

    print("Conectando a AWS RDS (MariaDB)...")

    try:
        cnx = conectarseBD()
        cursor = cnx.cursor()
        print("Conectado correctamente. Insertando datos en las 3 tablas...\n")

        # 1. ROLES (Usa ON DUPLICATE KEY UPDATE porque nombre_rol es UNIQUE)
        for nombre, descripcion in ROLES:
            cursor.execute(
                """
                INSERT INTO ROLES (nombre_rol, descripcion)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE descripcion = VALUES(descripcion)
                """,
                (nombre, descripcion),
            )
        print(f"Tabla ROLES poblada ({len(ROLES)} registros).")

        # 2. CATEGORIAS_ACOSO (Usa ON DUPLICATE KEY UPDATE porque nombre_categoria es UNIQUE)
        for nombre, descripcion in CATEGORIAS:
            cursor.execute(
                """
                INSERT INTO CATEGORIAS_ACOSO (nombre_categoria, descripcion)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE descripcion = VALUES(descripcion)
                """,
                (nombre, descripcion),
            )
        print(f"Tabla CATEGORIAS_ACOSO poblada ({len(CATEGORIAS)} registros).")

        # 3. INSTITUTOS
        for nombre, localidad, provincia in INSTITUTOS:
            email = fake.unique.email(domain="example.org")
            fecha_reg = fake.date_between_dates(
                date_start=date(2024, 1, 1),
                date_end=date(2025, 6, 30),
            )
            cursor.execute(
                """
                INSERT INTO INSTITUTOS (nombre, localidad, provincia, email_contacto, fecha_registro)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (nombre, localidad, provincia, email, fecha_reg),
            )
        print(f"Tabla INSTITUTOS poblada ({len(INSTITUTOS)} registros).")

        cnx.commit()
        print("\nPoblación de datos completada y guardada en AWS RDS.")

    except Exception as error:
        if cnx:
            cnx.rollback()
        print(f"\nERROR al poblar la base de datos: {error}")

    finally:
        if cursor:
            cursor.close()
        if cnx and cnx.is_connected():
            cnx.close()


if __name__ == "__main__":
    poblar_base_datos()