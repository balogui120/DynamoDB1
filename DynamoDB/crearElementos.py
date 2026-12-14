from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
import os


def crear_elementos_roles():
    dynamodb = conectarseDynamoDBResource()
    tabla = dynamodb.Table(os.getenv("TABLA_ROLES"))

    roles = [
        {
            'id_rol': '1',
            'nombre_rol': 'Administrador',
            'descripcion': 'Gestión completa del sistema y configuración.'
        },
        {
            'id_rol': '2',
            'nombre_rol': 'Orientador',
            'descripcion': 'Seguimiento de comunicaciones y acciones de convivencia.'
        },
        {
            'id_rol': '3',
            'nombre_rol': 'Profesor',
            'descripcion': 'Docente y colaborador en la prevención del acoso.'
        },
        {
            'id_rol': '4',
            'nombre_rol': 'Alumno',
            'descripcion': 'Estudiante participante en las encuestas.'
        },
    ]

    for rol in roles:
        tabla.put_item(Item=rol)

    print(f"Insertados {len(roles)} registros en '{tabla.name}'.")
    mostrarElementosTabla(tabla)


if __name__ == "__main__":
    crear_elementos_roles()
