from DynamoDB.conectarse import conectarseDynamoDBCliente
import os


def crear_tabla_institutos():
    dynamodb = conectarseDynamoDBCliente()
    nombre_tabla = os.getenv("TABLA_INSTITUTOS")

    tabla = dynamodb.create_table(
        TableName=nombre_tabla,
        AttributeDefinitions=[
            {'AttributeName': 'provincia', 'AttributeType': 'S'},      # Partition Key
            {'AttributeName': 'id_instituto', 'AttributeType': 'S'},   # Sort Key tabla principal
            {'AttributeName': 'localidad', 'AttributeType': 'S'},      # Sort Key LSI
        ],
        KeySchema=[
            {'AttributeName': 'provincia', 'KeyType': 'HASH'},      # Partition Key
            {'AttributeName': 'id_instituto', 'KeyType': 'RANGE'}   # Sort Key tabla principal
        ],
        LocalSecondaryIndexes=[
            {
                'IndexName': 'LocalidadIndex',  # Sort Key LSI
                'KeySchema': [
                    {'AttributeName': 'provincia', 'KeyType': 'HASH'},
                    {'AttributeName': 'localidad', 'KeyType': 'RANGE'}
                ],
                'Projection': {
                    'ProjectionType': 'ALL'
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
    crear_tabla_institutos()
