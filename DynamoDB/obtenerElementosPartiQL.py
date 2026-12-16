from DynamoDB.conectarse import conectarseDynamoDBCliente
import os


def _ejecutar_partiql(dynamodb, consulta):
    respuesta = dynamodb.execute_statement(Statement=consulta)
    return respuesta.get('Items', [])


def obtener_elementos_partiql():
    dynamodb = conectarseDynamoDBCliente()

    tabla_roles = os.getenv("TABLA_ROLES")
    tabla_institutos = os.getenv("TABLA_INSTITUTOS")
    tabla_categorias = os.getenv("TABLA_CATEGORIAS")

    print("Roles (PartiQL):")
    for item in _ejecutar_partiql(
        dynamodb,
        f'SELECT * FROM "{tabla_roles}" WHERE id_rol = \'1\''
    ):
        print(item)

    print("Institutos (PartiQL):")
    for item in _ejecutar_partiql(
        dynamodb,
        f'SELECT nombre, localidad, provincia FROM "{tabla_institutos}" WHERE provincia = \'Sevilla\''
    ):
        print(item)

    print("Categorias (PartiQL):")
    for item in _ejecutar_partiql(
        dynamodb,
        f'SELECT * FROM "{tabla_categorias}" WHERE id_categoria = \'1\''
    ):
        print(item)


if __name__ == "__main__":
    obtener_elementos_partiql()
