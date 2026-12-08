import os
import sys
import json
import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from boto3.dynamodb.conditions import Attr
from DynamoDB.conectarse import (
    conectarseDynamoDBResource,
    TABLA_INSTITUTOS,
    TABLA_ROLES,
    TABLA_CATEGORIAS,
)
from RDS.conectarse import conectarseBD

print("== Generar un JSON unico uniendo DynamoDB y RDS ==")
print("Aplica filtros en las dos bases y escribe 'resultado.json' con la "
      "informacion combinada.\n")

dynamodb = conectarseDynamoDBResource()

institutos_dynamo = dynamodb.Table(TABLA_INSTITUTOS).scan(
    FilterExpression=Attr("provincia").eq("Madrid")).get("Items", [])

roles_dynamo = dynamodb.Table(TABLA_ROLES).scan(
    FilterExpression=Attr("id_rol").is_in(["1", "2", "3"])).get("Items", [])

categorias_dynamo = dynamodb.Table(TABLA_CATEGORIAS).scan(
    IndexName="NombreCategoriaIndex",
    FilterExpression=Attr("nombre_categoria").is_in(["Verbal", "Ciberacoso"])
).get("Items", [])

dynamo = {
    "institutos": institutos_dynamo,
    "roles": roles_dynamo,
    "categorias_acoso": categorias_dynamo,
}

cnx = conectarseBD()
cursor = cnx.cursor(dictionary=True)

cursor.execute("SELECT * FROM INSTITUTOS WHERE provincia = %s", ("Madrid",))
institutos_rds = cursor.fetchall()

cursor.execute("SELECT * FROM ROLES WHERE id_rol IN (1, 2, 3) ORDER BY id_rol")
roles_rds = cursor.fetchall()

cursor.execute(
    "SELECT * FROM CATEGORIAS_ACOSO "
    "WHERE nombre_categoria IN (%s, %s) ORDER BY id_categoria",
    ("Verbal", "Ciberacoso"))
categorias_rds = cursor.fetchall()

cursor.close()
cnx.close()

rds = {
    "institutos": institutos_rds,
    "roles": roles_rds,
    "categorias_acoso": categorias_rds,
}

unificado = {}
grupos = [
    ("institutos", "id_instituto", institutos_dynamo, institutos_rds),
    ("roles", "id_rol", roles_dynamo, roles_rds),
    ("categorias_acoso", "id_categoria", categorias_dynamo, categorias_rds),
]

for nombre, id_key, lista_dynamo, lista_rds in grupos:
    mapa = {}
    for registro in lista_dynamo:
        clave = str(registro[id_key])
        entrada = mapa.setdefault(clave, {"id": clave, "fuentes": []})
        for campo, valor in registro.items():
            if campo != id_key:
                entrada[campo] = valor
        entrada["fuentes"].append("dynamodb")
    for registro in lista_rds:
        clave = str(registro[id_key])
        entrada = mapa.setdefault(clave, {"id": clave, "fuentes": []})
        for campo, valor in registro.items():
            if campo != id_key:
                entrada[campo] = valor
        entrada["fuentes"].append("rds")
    unificado[nombre] = [mapa[clave] for clave in sorted(mapa)]

resultado = {
    "generado": datetime.datetime.now().isoformat(timespec="seconds"),
    "filtros": {
        "institutos": "provincia = Madrid",
        "roles": "id_rol en (1, 2, 3)",
        "categorias_acoso": "nombre_categoria en (Verbal, Ciberacoso)",
    },
    "dynamodb": dynamo,
    "rds": rds,
    "unificado": unificado,
}

fichero_salida = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "resultado.json")

with open(fichero_salida, "w", encoding="utf-8") as fichero:
    json.dump(resultado, fichero, indent=2, ensure_ascii=False, default=str)

print(f"Archivo generado: {fichero_salida}")
print(json.dumps(unificado, indent=2, ensure_ascii=False, default=str))
