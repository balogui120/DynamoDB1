from DynamoDB.conectarse import conectarseDynamoDBCliente

dynamodb = conectarseDynamoDBCliente()

dynamodb.create_table(
    TableName='alimento',
    KeySchema=[
        {'AttributeName': 'id_alimento', 'KeyType': 'HASH'}
    ],
    AttributeDefinitions=[
        {'AttributeName': 'id_alimento', 'AttributeType': 'S'},
        {'AttributeName': 'nombre_alimento', 'AttributeType': 'S'}
    ],
    GlobalSecondaryIndexes=[
        {
            'IndexName': 'NombreAlimentoIndex',
            'KeySchema': [
                {'AttributeName': 'nombre_alimento', 'KeyType': 'HASH'}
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
waiter.wait(TableName='alimento')

print(dynamodb.list_tables())