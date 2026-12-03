from DynamoDB.conectarse import conectarseDynamoDBCliente 

dynamodb = conectarseDynamoDBCliente()


consulta = """
SELECT *
FROM "Usuario"
WHERE nombre = 'Carlos Gómez'
"""

respuesta = dynamodb.execute_statement(Statement=consulta)

usuario = respuesta['Items']
for user in usuario:
    print(user)