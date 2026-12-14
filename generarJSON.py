import datetime
from decimal import Decimal
import json
import os
import sys
from boto3.dynamodb.conditions import Attr
from dotenv import load_dotenv

# Asegura que Python encuentre las carpetas DynamoDB y RDS al ejecutar desde cualquier ruta
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from DynamoDB.conectarse import conectarseDynamoDBResource
from RDS.conectarse import conectarseBD

load_dotenv()

# Nombres de las tablas en DynamoDB (leídos directamente de tu .env)
TABLA_INSTITUTOS = os.getenv("TABLA_INSTITUTOS", "institutos")
TABLA_ROLES = os.getenv("TABLA_ROLES", "roles")
TABLA_CATEGORIAS = os.getenv("TABLA_CATEGORIAS", "categorias_acoso")


def escanear_completo(tabla, **kwargs):
    """Ejecuta scan() manejando la paginación automática de DynamoDB."""
    items = []
    respuesta = tabla.scan(**kwargs)
    items.extend(respuesta.get("Items", []))

    while "LastEvaluatedKey" in respuesta:
        respuesta = tabla.scan(
            ExclusiveStartKey=respuesta["LastEvaluatedKey"], **kwargs
        )
        items.extend(respuesta.get("Items", []))

    return items


def serializar_json(obj):
    """Convierte Decimal y fechas/horas a tipos nativos de JSON."""
    if isinstance(obj, Decimal):
        return int(obj) if obj % 1 == 0 else float(obj)
    if isinstance(obj, (datetime.date, datetime.datetime)):
        return obj.isoformat()
    return str(obj)


def generar_json_unificado():
    print("== Generar un JSON único uniendo DynamoDB y RDS ==")
    print(
        "Aplica filtros en las dos bases y escribe 'resultado.json' con la "
        "información combinada.\n"
    )

    # 1. CONSULTAS EN DYNAMODB
    dynamodb = conectarseDynamoDBResource()

    # Nota: Usamos "Sevilla" y "Acoso Verbal" para coincidir con los datos poblados
    provincia_filtro = "Sevilla"
    roles_filtro = [1, 2, 3]
    categorias_filtro = ["Acoso Verbal", "Ciberacoso"]

    institutos_dynamo = escanear_completo(
        dynamodb.Table(TABLA_INSTITUTOS),
        FilterExpression=Attr("provincia").eq(provincia_filtro),
    )

    # Incluye enteros y strings por si id_rol se guardó como Number o String en DynamoDB
    roles_dynamo = escanear_completo(
        dynamodb.Table(TABLA_ROLES),
        FilterExpression=Attr("id_rol").is_in(
            roles_filtro + [str(r) for r in roles_filtro]
        ),
    )

    # Si tienes el GSI 'NombreCategoriaIndex' creado, lo usa; si no, quita IndexName
    categorias_dynamo = escanear_completo(
        dynamodb.Table(TABLA_CATEGORIAS),
        IndexName="NombreCategoriaIndex",
        FilterExpression=Attr("nombre_categoria").is_in(categorias_filtro),
    )

    dynamo = {
        "institutos": institutos_dynamo,
        "roles": roles_dynamo,
        "categorias_acoso": categorias_dynamo,
    }

    # 2. CONSULTAS EN RDS (MariaDB)
    cnx = conectarseBD()
    cursor = cnx.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM INSTITUTOS WHERE provincia = %s ORDER BY id_instituto",
            (provincia_filtro,),
        )
        institutos_rds = cursor.fetchall()

        cursor.execute(
            "SELECT * FROM ROLES WHERE id_rol IN (1, 2, 3) ORDER BY id_rol"
        )
        roles_rds = cursor.fetchall()

        cursor.execute(
            "SELECT * FROM CATEGORIAS_ACOSO "
            "WHERE nombre_categoria IN (%s, %s) ORDER BY id_categoria",
            tuple(categorias_filtro),
        )
        categorias_rds = cursor.fetchall()
    finally:
        cursor.close()
        cnx.close()

    rds = {
        "institutos": institutos_rds,
        "roles": roles_rds,
        "categorias_acoso": categorias_rds,
    }

    # 3. UNIFICACIÓN DE RESULTADOS
    unificado = {}
    grupos = [
        ("institutos", "id_instituto", institutos_dynamo, institutos_rds),
        ("roles", "id_rol", roles_dynamo, roles_rds),
        ("categorias_acoso", "id_categoria", categorias_dynamo, categorias_rds),
    ]

    for nombre, id_key, lista_dynamo, lista_rds in grupos:
        mapa = {}

        for registro in lista_dynamo:
            if id_key not in registro:
                continue
            clave = str(registro[id_key])
            entrada = mapa.setdefault(clave, {"id": clave, "fuentes": []})
            for campo, valor in registro.items():
                if campo != id_key:
                    entrada[campo] = valor
            if "dynamodb" not in entrada["fuentes"]:
                entrada["fuentes"].append("dynamodb")

        for registro in lista_rds:
            if id_key not in registro:
                continue
            clave = str(registro[id_key])
            entrada = mapa.setdefault(clave, {"id": clave, "fuentes": []})
            for campo, valor in registro.items():
                if campo != id_key:
                    entrada[campo] = valor
            if "rds" not in entrada["fuentes"]:
                entrada["fuentes"].append("rds")

        claves_ordenadas = sorted(
            mapa.keys(), key=lambda x: int(x) if x.isdigit() else x
        )
        unificado[nombre] = [mapa[clave] for clave in claves_ordenadas]

    # 4. GUARDAR JSON FINAL
    resultado = {
        "generado": datetime.datetime.now().isoformat(timespec="seconds"),
        "filtros": {
            "institutos": f"provincia = {provincia_filtro}",
            "roles": f"id_rol en {tuple(roles_filtro)}",
            "categorias_acoso": f"nombre_categoria en {tuple(categorias_filtro)}",
        },
        "dynamodb": dynamo,
        "rds": rds,
        "unificado": unificado,
    }

    fichero_salida = os.path.join(BASE_DIR, "resultado.json")

    with open(fichero_salida, "w", encoding="utf-8") as fichero:
        json.dump(
            resultado,
            fichero,
            indent=2,
            ensure_ascii=False,
            default=serializar_json,
        )

    print(f"Archivo generado: {fichero_salida}")
    print(
        json.dumps(
            unificado, indent=2, ensure_ascii=False, default=serializar_json
        )
    )


if __name__ == "__main__":
    generar_json_unificado()