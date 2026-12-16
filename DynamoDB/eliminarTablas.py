import os

from botocore.exceptions import ClientError

from DynamoDB.conectarse import conectarseDynamoDBCliente


def eliminar_tablas():
    dynamodb = conectarseDynamoDBCliente()
    nombres = [
        os.getenv("TABLA_ROLES"),
        os.getenv("TABLA_INSTITUTOS"),
        os.getenv("TABLA_CATEGORIAS"),
    ]

    for nombre in nombres:
        if not nombre:
            print("Nombre de tabla vacío en el entorno, se omite.")
            continue
        try:
            dynamodb.delete_table(TableName=nombre)
            waiter = dynamodb.get_waiter('table_not_exists')
            waiter.wait(TableName=nombre)
            print(f"Tabla '{nombre}' eliminada.")
        except ClientError as e:
            code = e.response.get('Error', {}).get('Code')
            if code == 'ResourceNotFoundException':
                print(f"Tabla '{nombre}' no existe, se omite.")
            else:
                raise

    print("Tablas restantes:", dynamodb.list_tables().get('TableNames', []))


if __name__ == "__main__":
    eliminar_tablas()
