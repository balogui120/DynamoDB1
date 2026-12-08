import os
import sys
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from RDS.conectarse import conectarseBD

print("== Realizar 3 consultas en RDS y mostrarlas en JSON ==")
print("Ejecuta tres consultas distintas y muestra cada resultado como JSON.\n")

cnx = conectarseBD()
cursor = cnx.cursor(dictionary=True)

print("--- Consulta: Institutos por provincia ---")
sql = ("SELECT provincia, COUNT(*) AS total_institutos "
       "FROM INSTITUTOS GROUP BY provincia ORDER BY provincia")
print(f"SQL: {sql}")
cursor.execute(sql)
print(json.dumps(cursor.fetchall(), indent=2, ensure_ascii=False, default=str))
print()

print("--- Consulta: Roles disponibles ---")
sql = "SELECT id_rol, nombre_rol, descripcion FROM ROLES ORDER BY id_rol"
print(f"SQL: {sql}")
cursor.execute(sql)
print(json.dumps(cursor.fetchall(), indent=2, ensure_ascii=False, default=str))
print()

print("--- Consulta: Categorias de acoso ---")
sql = ("SELECT id_categoria, nombre_categoria, descripcion "
       "FROM CATEGORIAS_ACOSO ORDER BY id_categoria")
print(f"SQL: {sql}")
cursor.execute(sql)
print(json.dumps(cursor.fetchall(), indent=2, ensure_ascii=False, default=str))
print()

cursor.close()
cnx.close()
