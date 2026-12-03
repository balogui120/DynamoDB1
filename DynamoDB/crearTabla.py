from DynamoDB.conectarse import conectarseDynamoDBCliente 


dynamodb = conectarseDynamoDBCliente()

tabla = dynamodb.create_table(
    TableName='usuario',
    AttributeDefinitions=[
        {'AttributeName': 'id_usuario', 'AttributeType': 'S'},   # Partition Key
    ],
    KeySchema=[
        {'AttributeName': 'id_usuario', 'KeyType': 'HASH'},  # Partition Key
    ],
    ProvisionedThroughput={
        'ReadCapacityUnits': 5, #Numero de lecturas por segundo
        'WriteCapacityUnits': 5 #Numero de escrituras por segundo
    }
)

print(dynamodb.list_tables())