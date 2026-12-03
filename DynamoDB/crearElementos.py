from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
import os

dynamodb = conectarseDynamoDBResource()

tabla = dynamodb.Table(os.getenv("TABLA_USUARIO"))

usuario = [
    {
        'id_usuario': 'U001',
        'nombre': 'Lucía Martínez',
        'email': 'lucia.martinez@ejemplo.com',
    },
    {
        'id_usuario': 'U002',
        'nombre': 'Carlos Gómez',
        'email': 'carlos.gomez@ejemplo.com',
    },
    {
        'id_usuario': 'U003',
        'nombre': 'Elena Ruiz',
        'email': 'elena.ruiz@ejemplo.com',
    },
]

for user in usuario:
    tabla.put_item(
        Item={
            'id_usuario': user['id_usuario'],
            'nombre': user['nombre'],
            'email': user['email'],
        }
    )
    
mostrarElementosTabla(tabla)