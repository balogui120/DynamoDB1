import os

from DynamoDB.conectarse import conectarseDynamoDBResource


def actualizar_elementos():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    resp = tabla_roles.update_item(
        Key={'id_rol': '1'},
        UpdateExpression='SET descripcion = :d',
        ExpressionAttributeValues={':d': 'Gestión completa del sistema, configuración y auditoría.'},
        ReturnValues='ALL_NEW'
    )
    print("Rol actualizado:", resp.get('Attributes'))

    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    resp = tabla_institutos.update_item(
        Key={'provincia': 'Sevilla', 'id_instituto': '1'},
        UpdateExpression='SET email_contacto = :e',
        ExpressionAttributeValues={':e': 'contacto.sierravega@educacion.es'},
        ReturnValues='ALL_NEW'
    )
    print("Instituto actualizado:", resp.get('Attributes'))

    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))
    resp = tabla_categorias.update_item(
        Key={'id_categoria': '1'},
        UpdateExpression='SET descripcion = :d',
        ExpressionAttributeValues={':d': 'Insultos, burlas, motes ofensivos o amenazas verbales reiteradas.'},
        ReturnValues='ALL_NEW'
    )
    print("Categoria actualizada:", resp.get('Attributes'))


if __name__ == "__main__":
    actualizar_elementos()
