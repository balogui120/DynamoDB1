import decimal
import json
import os
from conectarse import conectarseBD
from dotenv import load_dotenv

load_dotenv()


def ejecutar_consultas():
    DB_NAME = os.getenv("DB_NAME")

    # conectarseBD() ya devuelve la conexión activa
    cnx = conectarseBD()
    cursor = cnx.cursor(dictionary=True)
    resultados = {}

    try:
        # Seleccionar la base de datos si está definida en el .env
        if DB_NAME:
            cursor.execute(f"USE {DB_NAME}")

        print("== Realizar 3 consultas en RDS y guardarlas en JSON ==\n")

        # 1. Consulta: Institutos por provincia
        print("--- Consulta: Institutos por provincia ---")
        sql_institutos = """
            SELECT provincia, COUNT(*) AS total_institutos
            FROM INSTITUTOS
            GROUP BY provincia
            ORDER BY provincia
        """
        cursor.execute(sql_institutos)
        resultados["institutos_por_provincia"] = cursor.fetchall()
        print(
            json.dumps(
                resultados["institutos_por_provincia"],
                indent=2,
                ensure_ascii=False,
                default=str,
            )
        )
        print()

        # 2. Consulta: Roles disponibles
        print("--- Consulta: Roles disponibles ---")
        sql_roles = (
            "SELECT id_rol, nombre_rol, descripcion FROM ROLES ORDER BY id_rol"
        )
        cursor.execute(sql_roles)
        resultados["roles_disponibles"] = cursor.fetchall()
        print(
            json.dumps(
                resultados["roles_disponibles"],
                indent=2,
                ensure_ascii=False,
                default=str,
            )
        )
        print()

        # 3. Consulta: Categorías de acoso
        print("--- Consulta: Categorias de acoso ---")
        sql_categorias = """
            SELECT id_categoria, nombre_categoria, descripcion
            FROM CATEGORIAS_ACOSO
            ORDER BY id_categoria
        """
        cursor.execute(sql_categorias)
        resultados["categorias_acoso"] = cursor.fetchall()
        print(
            json.dumps(
                resultados["categorias_acoso"],
                indent=2,
                ensure_ascii=False,
                default=str,
            )
        )
        print()

    finally:
        # Cerramos siempre cursor y conexión aunque ocurra un error
        cursor.close()
        cnx.close()

    return resultados


def guardar_resultados(resultados):
    """Guarda cada consulta en un archivo JSON separado dentro de la carpeta 'resultados'."""
    carpeta = "resultados"
    os.makedirs(carpeta, exist_ok=True)

    for nombre, datos in resultados.items():
        ruta = os.path.join(carpeta, f"{nombre}.json")

        # Convertir Decimals a float para evitar errores al serializar
        datos_convertidos = []
        for fila in datos:
            fila_conv = {
                k: (float(v) if isinstance(v, decimal.Decimal) else v)
                for k, v in fila.items()
            }
            datos_convertidos.append(fila_conv)

        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(
                datos_convertidos, f, indent=4, ensure_ascii=False, default=str
            )

        print(f"Archivo guardado: {ruta} ({len(datos_convertidos)} filas)")


# Bloque principal de ejecución
if __name__ == "__main__":
    datos_obtenidos = ejecutar_consultas()
    guardar_resultados(datos_obtenidos)