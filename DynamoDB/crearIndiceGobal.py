from DynamoDB.conectarse import conectarseDynamoDBCliente
import os


def crear_tabla_categorias():
    dynamodb = conectarseDynamoDBCliente()
    nombre_tabla = os.getenv("TABLA_CATEGORIAS")

    tabla = dynamodb.create_table(
        TableName=nombre_tabla,
        AttributeDefinitions=[
            {'AttributeName': 'id_categoria', 'AttributeType': 'S'},
            {'AttributeName': 'nombre_categoria', 'AttributeType': 'S'}
        ],
        KeySchema=[
            {'AttributeName': 'id_categoria', 'KeyType': 'HASH'}
        ],
        GlobalSecondaryIndexes=[
            {
                'IndexName': 'NombreCategoriaIndex',
                'KeySchema': [
                    {'AttributeName': 'nombre_categoria', 'KeyType': 'HASH'}
                ],
                'Projection': {
                    'ProjectionType': 'ALL'
                },
                'ProvisionedThroughput': {
                    'ReadCapacityUnits': 5,
                    'WriteCapacityUnits': 5
                }
            }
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
    crear_tabla_categorias()
