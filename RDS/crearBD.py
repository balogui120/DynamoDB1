import os
import sys

from dotenv import load_dotenv

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from RDS.conectarse import conectarseBD
except ModuleNotFoundError:
    from conectarse import conectarseBD

load_dotenv()


def create_bd():
    DB_NAME = os.getenv("DB_NAME")

    TABLES = {}
    TABLES['institutos'] = (
        "CREATE TABLE IF NOT EXISTS INSTITUTOS ("
        " id_instituto INT AUTO_INCREMENT PRIMARY KEY,"
        " nombre VARCHAR(100) NOT NULL,"
        " localidad VARCHAR(100),"
        " provincia VARCHAR(100),"
        " email_contacto VARCHAR(150),"
        " fecha_registro DATE NOT NULL)"
    )

    TABLES['roles'] = (
        "CREATE TABLE IF NOT EXISTS ROLES ("
        " id_rol INT AUTO_INCREMENT PRIMARY KEY,"
        " nombre_rol VARCHAR(50) NOT NULL UNIQUE,"
        " descripcion VARCHAR(255))"
    )

    TABLES['categorias_acoso'] = (
        "CREATE TABLE IF NOT EXISTS CATEGORIAS_ACOSO ("
        " id_categoria INT AUTO_INCREMENT PRIMARY KEY,"
        " nombre_categoria VARCHAR(50) NOT NULL UNIQUE,"
        " descripcion TEXT)"
    )

    cnx = conectarseBD(database="")
    cursor = cnx.cursor()

    try:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
        cursor.execute(f"USE `{DB_NAME}`")

        for name, ddl in TABLES.items():
            print(f"Creando tabla {name}...")
            cursor.execute(ddl)

        cnx.commit()
        print("Base de datos y tablas creadas correctamente.")
    finally:
        cursor.close()
        cnx.close()


if __name__ == "__main__":
    create_bd()
