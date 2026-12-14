from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
import os


def crear_elementos_categorias():
    dynamodb = conectarseDynamoDBResource()
    tabla = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))

    categorias = [
        {
            'id_categoria': '1',
            'nombre_categoria': 'Acoso Verbal',
            'descripcion': 'Insultos, burlas, motes ofensivos o amenazas verbales.'
        },
        {
            'id_categoria': '2',
            'nombre_categoria': 'Ciberacoso',
            'descripcion': 'Conductas de hostigamiento realizadas mediante medios digitales.'
        },
        {
            'id_categoria': '3',
            'nombre_categoria': 'Exclusión Social',
            'descripcion': 'Aislamiento intencionado o rechazo repetido dentro del grupo.'
        },
        {
            'id_categoria': '4',
            'nombre_categoria': 'Acoso Físico',
            'descripcion': 'Empujones, golpes o daños intencionados a pertenencias.'
        },
        {
            'id_categoria': '5',
            'nombre_categoria': 'Intimidación',
            'descripcion': 'Amenazas, coacciones o comportamientos destinados a generar miedo.'
        },
    ]

    for categoria in categorias:
        tabla.put_item(Item=categoria)

    print(f"Insertados {len(categorias)} registros en '{tabla.name}'.")
    mostrarElementosTabla(tabla)


if __name__ == "__main__":
    crear_elementos_categorias()
