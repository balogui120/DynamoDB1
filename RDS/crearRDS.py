import boto3
import os
from conectarse import ConnectRDS

rds = ConnectRDS()

rds.create_db_instance(
           DBInstanceIdentifier="stop-bullying-data", #Nombre de la instancia del RDS
           AllocatedStorage= 20, #El tamaño del RDS
           DBInstanceClass="db.t4g.micro", #Tipo de clase de la base de datos
           Engine="mariadb", # motor de base de datos
           DBName=os.getenv("DB_NAME"), #Nombre de la base de datos
           MasterUsername=os.getenv("DB_USER"), #usuario de la base de datos
           MasterUserPassword=os.getenv("DB_PASSWORD"), #password del usuario admin
           PubliclyAccessible=True #Publicar el RDS
 )


waiter = rds.get_waiter('db_instance_available') #Usaremos el waiter para continuar con el código cuando esté disponible el RDS
waiter.wait(DBInstanceIdentifier="stop-bullying-db")
 

info = rds.describe_db_instances(DBInstanceIdentifier="stop-bullying-db") 
endpoint = info['DBInstances'][0]['stop-bullying-data.czuoyk6ketea.us-east-1.rds.amazonaws.com']['Address'] #IMPORTANTE, necesitamos el endpoint para conectarnos a la base de datos

print(endpoint)
