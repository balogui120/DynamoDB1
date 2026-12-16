import os

from boto3.dynamodb.conditions import Attr

from DynamoDB.conectarse import conectarseDynamoDBResource


def _imprimir(items):
    for item in items:
        print(item)
    if not items:
        print("(sin resultados)")


def scan_filtrado():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    print("Roles (scan filtrado: nombre_rol = 'Profesor'):")
    resp = tabla_roles.scan(FilterExpression=Attr('nombre_rol').eq('Profesor'))
    _imprimir(resp.get('Items', []))

    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    print("Institutos (scan filtrado: provincia = 'Sevilla'):")
    resp = tabla_institutos.scan(FilterExpression=Attr('provincia').eq('Sevilla'))
    _imprimir(resp.get('Items', []))

    # En la tabla con índice global se usa el GSI para la consulta filtrada
    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))
    print("Categorias (scan sobre GSI NombreCategoriaIndex, nombre_categoria = 'Ciberacoso'):")
    resp = tabla_categorias.scan(
        IndexName='NombreCategoriaIndex',
        FilterExpression=Attr('nombre_categoria').eq('Ciberacoso')
    )
    _imprimir(resp.get('Items', []))


if __name__ == "__main__":
    scan_filtrado()
