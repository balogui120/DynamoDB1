from DynamoDB.conectarse import conectarseDynamoDBCliente
import os


def crear_tabla_roles():
    dynamodb = conectarseDynamoDBCliente()
    nombre_tabla = os.getenv("TABLA_ROLES")

    tabla = dynamodb.create_table(
        TableName=nombre_tabla,
        AttributeDefinitions=[
            {'AttributeName': 'id_rol', 'AttributeType': 'S'},  # Partition Key
        ],
        KeySchema=[
            {'AttributeName': 'id_rol', 'KeyType': 'HASH'},  # Partition Key
        ],
        ProvisionedThroughput={
            'ReadCapacityUnits': 5,
            'WriteCapacityUnits': 5
        }
    )

    waiter = dynamodb.get_waiter('table_exists')
    waiter.wait(TableName=nombre_tabla)

    print(f"Tabla '{nombre_tabla}' creada correctamente.")
    print(dynamodb.list_tables())
    return tabla


if __name__ == "__main__":
    crear_tabla_roles()
