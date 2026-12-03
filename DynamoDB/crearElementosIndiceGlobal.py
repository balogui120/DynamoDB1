from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
import os


dynamodb = conectarseDynamoDBResource()

tabla = dynamodb.Table(os.getenv("TABLA_ALIMENTO"))

alimento = [
    {
        'id_alimento': 'A001',
        'nombre_alimento': 'Pechuga de pollo',
        'categoria': 'Proteína',
        'calorias': 165,
        'proteinas': 31
    },
    {
        'id_alimento': 'A002',
        'nombre_alimento': 'Avena',
        'categoria': 'Cereal',
        'calorias': 389,
        'proteinas': 17
    },
    {
        'id_alimento': 'A003',
        'nombre_alimento': 'Aguacate',
        'categoria': 'Grasa saludable',
        'calorias': 160,
        'proteinas': 2
    },
    {
        'id_alimento': 'A004',
        'nombre_alimento': 'Salmón',
        'categoria': 'Pescado',
        'calorias': 208,
        'proteinas': 20
    },
    {
        'id_alimento': 'A005',
        'nombre_alimento': 'Brócoli',
        'categoria': 'Verdura',
        'calorias': 34,
        'proteinas': 3
    }
]

for alimentos in alimento:
    tabla.put_item(
        Item={
            'id_alimento': alimentos['id_alimento'],
            'nombre_alimento': alimentos['nombre_alimento'],
            'categoria': alimentos['categoria'],
            'calorias': alimentos['calorias'],
            'proteinas': alimentos['proteinas']
        }
    )

mostrarElementosTabla(tabla)