from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
import os


dynamodb = conectarseDynamoDBResource()

tabla = dynamodb.Table(os.getenv("TABLA_PERFIL"))

perfiles = [
    {
        'id_perfil': 'P001',
        'id_usuario': 'U001',
        'objetivo': 'Perder peso',
        'calorias_diarias': 1800,
        'alergias': ['Gluten'],
        'nivel_actividad': 'Moderado'
    },
    {
        'id_perfil': 'P002',
        'id_usuario': 'U002',
        'objetivo': 'Ganar masa muscular',
        'calorias_diarias': 2600,
        'alergias': ['Ninguna'],
        'nivel_actividad': 'Alto'
    },
    {
        'id_perfil': 'P003',
        'id_usuario': 'U003',
        'objetivo': 'Mantener peso',
        'calorias_diarias': 2000,
        'alergias': ['Lactosa', 'Frutos secos'],
        'nivel_actividad': 'Ligero'
    }
]

for perfil in perfiles:
    tabla.put_item(
        Item={
            'id_perfil': perfil['id_perfil'],
            'id_usuario': perfil['id_usuario'],
            'objetivo': perfil['objetivo'],
            'calorias_diarias': perfil['calorias_diarias'],
            'alergias': perfil['alergias'],
            'nivel_actividad': perfil['nivel_actividad']
        }
    )

mostrarElementosTabla(tabla)