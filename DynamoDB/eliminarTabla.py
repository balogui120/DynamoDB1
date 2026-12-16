import os

from DynamoDB.conectarse import conectarseDynamoDBCliente


def eliminar_tabla(nombre_tabla):
    dynamodb = conectarseDynamoDBCliente()
    dynamodb.delete_table(TableName=nombre_tabla)
    waiter = dynamodb.get_waiter('table_not_exists')
    waiter.wait(TableName=nombre_tabla)
    print(f"Tabla '{nombre_tabla}' eliminada.")
    print(dynamodb.list_tables())


if __name__ == "__main__":
    tabla = os.getenv("TABLA_A_ELIMINAR") or os.getenv("TABLA_ROLES")
    if not tabla:
        raise SystemExit("Define TABLA_A_ELIMINAR (o TABLA_ROLES) en el entorno/.env")
    eliminar_tabla(tabla)
