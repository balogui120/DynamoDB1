from DynamoDB.conectarse import conectarseDynamoDBResource
import os 

dynamodb = conectarseDynamoDBResource()

tabla = dynamodb.Table(os.getenv("TABLA"))

respuesta = tabla.get_item(
        Key={
            'id_usuario': 'U002'
        },
        ProjectionExpression="nombre, email"
)

user = respuesta['Item']
print(user)