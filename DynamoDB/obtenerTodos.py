import os

from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla


def obtener_todos():
    dynamodb = conectarseDynamoDBResource()

    for nombre_env in ("TABLA_ROLES", "TABLA_INSTITUTOS", "TABLA_CATEGORIAS"):
        tabla = dynamodb.Table(os.getenv(nombre_env))
        print(f"--- Todos los registros de {tabla.name} ---")
        mostrarElementosTabla(tabla)


if __name__ == "__main__":
    obtener_todos()
