from conectarse import conectarseBD
from dotenv import load_dotenv

load_dotenv()

cnx = conectarseBD()
cursor = cnx.cursor()

cursor.execute("SHOW TABLES;")

for tabla in cursor:
    print(tabla[0])

cursor.close()
cnx.close()