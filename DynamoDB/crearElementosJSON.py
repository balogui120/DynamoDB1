from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
from decimal import Decimal
import os

dynamodb = conectarseDynamoDBResource()

tabla = dynamodb.Table(os.getenv("TABLA_USUARIO"))

usuarios = [
    {
        'id_usuario': 'U001',
        'nombre': 'Ana López',
        'edad': 28,
        'plan': 'Premium',
        'historial_peso': [Decimal('64.5'), Decimal('63.8'), Decimal('63.2')],
        'preferencias': ['sin gluten', 'alto en proteína', 'mediterránea'],
        'direccion': {'ciudad': 'Madrid', 'pais': 'España', 'codigo_postal': '28001'},
        'fecha_baja': None,
        'foto_perfil': b'',
        'escaneos_binarios': [b''],
        'alergias': ['gluten', 'marisco']
    },
    {
        'id_usuario': 'U002',
        'nombre': 'Carlos Gómez',
        'edad': 34,
        'plan': 'Básico',
        'historial_peso': [Decimal('81.0'), Decimal('80.4'), Decimal('79.9')],
        'preferencias': ['ganar músculo', 'bajo en azúcar'],
        'direccion': {'ciudad': 'Barcelona', 'pais': 'España', 'codigo_postal': '08001'},
        'fecha_baja': None,
        'foto_perfil': b'',
        'escaneos_binarios': [b''],
        'alergias': ['ninguna']
    },
    {
        'id_usuario': 'U003',
        'nombre': 'Laura Martínez',
        'edad': 25,
        'plan': 'Premium',
        'historial_peso': [Decimal('58.2'), Decimal('58.0'), Decimal('57.8')],
        'preferencias': ['vegetariana', 'orgánico'],
        'direccion': {'ciudad': 'Valencia', 'pais': 'España', 'codigo_postal': '46001'},
        'fecha_baja': None,
        'foto_perfil': b'',
        'escaneos_binarios': [b''],
        'alergias': ['lactosa', 'frutos secos']
    },
    {
        'id_usuario': 'U004',
        'nombre': 'Javier Ruiz',
        'edad': 41,
        'plan': 'Básico',
        'historial_peso': [Decimal('90.5'), Decimal('89.2'), Decimal('88.0')],
        'preferencias': ['bajo en sodio', 'sin ultraprocesados'],
        'direccion': {'ciudad': 'Sevilla', 'pais': 'España', 'codigo_postal': '41001'},
        'fecha_baja': None,
        'foto_perfil': b'',
        'escaneos_binarios': [b''],
        'alergias': ['huevo']
    },
    {
        'id_usuario': 'U005',
        'nombre': 'Elena Torres',
        'edad': 30,
        'plan': 'Premium',
        'historial_peso': [Decimal('67.0'), Decimal('66.5'), Decimal('66.1')],
        'preferencias': ['vegana', 'alto en fibra'],
        'direccion': {'ciudad': 'Bilbao', 'pais': 'España', 'codigo_postal': '48001'},
        'fecha_baja': None,
        'foto_perfil': b'',
        'escaneos_binarios': [b''],
        'alergias': ['soja']
    }
]

for usuario in usuarios:
    tabla.put_item(Item=usuario)

mostrarElementosTabla(tabla)