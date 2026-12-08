import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()

config = {
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "host": os.getenv("RDS_ENDPOINT")
}

cnx = mysql.connector.connect(**config)
cursor = cnx.cursor()

cursor.execute("SHOW TABLES;")

for tabla in cursor:
    print(tabla[0])

cursor.close()
cnx.close()