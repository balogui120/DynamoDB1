from DynamoDB.conectarse import conectarseDynamoDBCliente

dynamodb = conectarseDynamoDBCliente()

tabla = dynamodb.create_table(
    TableName='perfil_nutricional',
    AttributeDefinitions=[
        {'AttributeName': 'id_perfil', 'AttributeType': 'S'},   # Partition Key
        {'AttributeName': 'calorias_diarias', 'AttributeType': 'N'}, # Sort Key tabla principal
    ],
    KeySchema=[
        {'AttributeName': 'id_perfil', 'KeyType': 'HASH'}, # Partition Key
        {'AttributeName': 'calorias_diarias', 'KeyType': 'RANGE'} # Sort Key tabla principal
    ],
    LocalSecondaryIndexes=[
        {
            'IndexName': 'CaloriasDiariasIndex', # Sort Key LSI
            'KeySchema': [
                {'AttributeName': 'id_perfil', 'KeyType': 'HASH'},
                {'AttributeName': 'calorias_diarias', 'KeyType': 'RANGE'}
            ],
            'Projection': {
                'ProjectionType': 'ALL' # Puede ser ALL, KEYS_ONLY o INCLUDE
            }
        }
    ],
    ProvisionedThroughput={
        'ReadCapacityUnits': 5, #Numero de lecturas por segundo
        'WriteCapacityUnits': 5 #Numero de escrituras por segundo
    }
)

print(dynamodb.list_tables())