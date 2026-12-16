import os

from boto3.dynamodb.conditions import Attr

from DynamoDB.conectarse import conectarseDynamoDBResource


def _imprimir(items):
    for item in items:
        print(item)
    if not items:
        print("(sin resultados)")


def filtros_multiples():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    print("Roles (filtros multiples: id_rol in [1,3,4] y nombre_rol contiene 'o'):")
    resp = tabla_roles.scan(
        FilterExpression=Attr('id_rol').is_in(['1', '3', '4']) & Attr('nombre_rol').contains('o')
    )
    _imprimir(resp.get('Items', []))

    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    print("Institutos (filtros multiples: provincia='Sevilla' y localidad='Dos Hermanas'):")
    resp = tabla_institutos.scan(
        FilterExpression=Attr('provincia').eq('Sevilla') & Attr('localidad').eq('Dos Hermanas')
    )
    _imprimir(resp.get('Items', []))

    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))
    print("Categorias (filtros multiples: nombre_categoria in [Acoso Verbal,Ciberacoso] y descripcion contiene 'medios'):")
    resp = tabla_categorias.scan(
        FilterExpression=Attr('nombre_categoria').is_in(['Acoso Verbal', 'Ciberacoso']) & Attr('descripcion').contains('medios')
    )
    _imprimir(resp.get('Items', []))


if __name__ == "__main__":
    filtros_multiples()
