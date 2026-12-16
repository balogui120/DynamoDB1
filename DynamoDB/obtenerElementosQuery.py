from DynamoDB.conectarse import conectarseDynamoDBResource
import os
from boto3.dynamodb.conditions import Key


def obtener_elementos_query():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    respuesta = tabla_roles.query(
        KeyConditionExpression=Key('id_rol').eq('1')
    )
    print("Roles (query por id_rol):")
    for item in respuesta.get('Items', []):
        print(item)

    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    respuesta = tabla_institutos.query(
        KeyConditionExpression=Key('provincia').eq('Sevilla')
    )
    print("Institutos (query por provincia):")
    for item in respuesta.get('Items', []):
        print(item)

    respuesta = tabla_institutos.query(
        IndexName='LocalidadIndex',
        KeyConditionExpression=Key('provincia').eq('Sevilla') & Key('localidad').eq('Dos Hermanas')
    )
    print("Institutos (LSI LocalidadIndex, Sevilla/Dos Hermanas):")
    for item in respuesta.get('Items', []):
        print(item)

    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))
    respuesta = tabla_categorias.query(
        IndexName='NombreCategoriaIndex',
        KeyConditionExpression=Key('nombre_categoria').eq('Ciberacoso')
    )
    print("Categorias (GSI NombreCategoriaIndex):")
    for item in respuesta.get('Items', []):
        print(item)


if __name__ == "__main__":
    obtener_elementos_query()
