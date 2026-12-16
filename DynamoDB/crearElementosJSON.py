import json
import os

from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTADOS_DIR = os.path.join(BASE_DIR, "resultados")


def _cargar_json(nombre_archivo):
    ruta = os.path.join(RESULTADOS_DIR, nombre_archivo)
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)


def crear_elementos_desde_json():
    dynamodb = conectarseDynamoDBResource()

    tabla_roles = dynamodb.Table(os.getenv("TABLA_ROLES"))
    roles = _cargar_json("roles_disponibles.json")
    for rol in roles:
        item = dict(rol)
        item["id_rol"] = str(item["id_rol"])
        tabla_roles.put_item(Item=item)
    print(f"Insertados {len(roles)} registros en '{tabla_roles.name}'.")
    mostrarElementosTabla(tabla_roles)

    tabla_categorias = dynamodb.Table(os.getenv("TABLA_CATEGORIAS"))
    categorias = _cargar_json("categorias_acoso.json")
    for categoria in categorias:
        item = dict(categoria)
        item["id_categoria"] = str(item["id_categoria"])
        tabla_categorias.put_item(Item=item)
    print(f"Insertados {len(categorias)} registros en '{tabla_categorias.name}'.")
    mostrarElementosTabla(tabla_categorias)

    tabla_institutos = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))
    institutos = [
        {
            "id_instituto": "1",
            "nombre": "IES Sierra de la Vega",
            "localidad": "Sevilla",
            "provincia": "Sevilla",
            "email_contacto": "sierravega@educacion.es",
            "fecha_registro": "2024-01-15",
        },
        {
            "id_instituto": "2",
            "nombre": "IES Almenara",
            "localidad": "Dos Hermanas",
            "provincia": "Sevilla",
            "email_contacto": "almenara@educacion.es",
            "fecha_registro": "2024-02-20",
        },
        {
            "id_instituto": "3",
            "nombre": "IES Mar Mediterráneo",
            "localidad": "Málaga",
            "provincia": "Málaga",
            "email_contacto": "mediterraneo@educacion.es",
            "fecha_registro": "2024-03-05",
        },
        {
            "id_instituto": "4",
            "nombre": "IES Guadalquivir",
            "localidad": "Córdoba",
            "provincia": "Córdoba",
            "email_contacto": "guadalquivir@educacion.es",
            "fecha_registro": "2024-04-10",
        },
        {
            "id_instituto": "5",
            "nombre": "IES Los Olivos",
            "localidad": "Granada",
            "provincia": "Granada",
            "email_contacto": "losolivos@educacion.es",
            "fecha_registro": "2024-05-02",
        },
    ]
    for instituto in institutos:
        tabla_institutos.put_item(Item=instituto)
    print(f"Insertados {len(institutos)} registros en '{tabla_institutos.name}'.")
    mostrarElementosTabla(tabla_institutos)


if __name__ == "__main__":
    crear_elementos_desde_json()
