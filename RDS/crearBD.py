import mysql.connector
from dotenv import load_dotenv, find_dotenv
import os

load_dotenv(find_dotenv())

def create_bd(endpoint):

    # Configura la conexión a MySQL
    config = {
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": endpoint
    }

    DB_NAME = os.getenv("DB_NAME")

    # Definición de las tablas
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

    # Conexión y creación
    cnx = mysql.connector.connect(**config)
    cursor = cnx.cursor()

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    cursor.execute(f"USE {DB_NAME}")

    for name, ddl in TABLES.items():
        print(f"Creando tabla {name}...")
        cursor.execute(ddl)

    print("Base de datos y tablas creadas correctamente.")

    cursor.close()
    cnx.close()

# Ejecuta la función pasándole el endpoint guardado en el .env
if __name__ == "__main__":
    create_bd(os.getenv("INSTANCE_ID"))