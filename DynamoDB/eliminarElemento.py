import os

from boto3.dynamodb.conditions import Key

from DynamoDB.conectarse import conectarseDynamoDBResource


def eliminar_elementos():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    resp = tabla_roles.delete_item(
        Key={'id_rol': '4'},
        ConditionExpression='attribute_exists(id_rol)',
        ReturnValues='ALL_OLD'
    )
    print("Rol eliminado (condicional, attribute_exists):", resp.get('Attributes'))

    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    resp = tabla_institutos.delete_item(
        Key={'provincia': 'Granada', 'id_instituto': '5'},
        ConditionExpression='attribute_exists(id_instituto) AND provincia = :p',
        ExpressionAttributeValues={':p': 'Granada'},
        ReturnValues='ALL_OLD'
    )
    print("Instituto eliminado (condicional):", resp.get('Attributes'))

    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))
    consulta = tabla_categorias.query(
        IndexName='NombreCategoriaIndex',
        KeyConditionExpression=Key('nombre_categoria').eq('Intimidación')
    )
    items = consulta.get('Items', [])
    if not items:
        print("Categoria (global): no se encontró 'Intimidación' para eliminar.")
        return
    id_categoria = items[0]['id_categoria']
    resp = tabla_categorias.delete_item(
        Key={'id_categoria': id_categoria},
        ConditionExpression='nombre_categoria = :n',
        ExpressionAttributeValues={':n': 'Intimidación'},
        ReturnValues='ALL_OLD'
    )
    print("Categoria eliminada (localizada por GSI, borrado condicional):", resp.get('Attributes'))


if __name__ == "__main__":
    eliminar_elementos()
