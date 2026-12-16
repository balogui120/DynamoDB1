from DynamoDB.conectarse import conectarseDynamoDBResource
import os


def obtener_un_elemento_por_tabla():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))

    rol = tabla_roles.get_item(
        Key={'id_rol': '1'},
        ProjectionExpression='id_rol, nombre_rol, descripcion'
    ).get('Item')
    print("Rol:", rol)

    instituto = tabla_institutos.get_item(
        Key={'provincia': 'Sevilla', 'id_instituto': '1'},
        ProjectionExpression='provincia, id_instituto, nombre, localidad'
    ).get('Item')
    print("Instituto:", instituto)

    categoria = tabla_categorias.get_item(
        Key={'id_categoria': '1'},
        ProjectionExpression='id_categoria, nombre_categoria, descripcion'
    ).get('Item')
    print("Categoria:", categoria)


if __name__ == "__main__":
    obtener_un_elemento_por_tabla()
