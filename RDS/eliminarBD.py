import os
import sys

from dotenv import load_dotenv

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from RDS.conectarse import conectarseBD
except ModuleNotFoundError:
    from conectarse import conectarseBD

load_dotenv()


def eliminar_bd():
    db_name = os.getenv("DB_NAME")
    if not db_name:
        raise SystemExit("DB_NAME no está definido en el entorno/.env")

    cnx = conectarseBD(database="")
    cursor = cnx.cursor()
    try:
        cursor.execute(f"DROP DATABASE IF EXISTS `{db_name}`")
        cnx.commit()
        print(f"Base de datos '{db_name}' eliminada (o no existía).")
    finally:
        cursor.close()
        cnx.close()


if __name__ == "__main__":
    eliminar_bd()
