import os
from dotenv import load_dotenv
from conectarse import ConnectRDS

load_dotenv()

rds = ConnectRDS()
instance_id = os.getenv("INSTANCE_ID")

print(f"Creando instancia RDS '{instance_id}'...")
rds.create_db_instance(
    DBInstanceIdentifier=instance_id,
    AllocatedStorage=20,
    DBInstanceClass="db.t4g.micro",
    Engine="mariadb",
    DBName=os.getenv("DB_NAME"),
    MasterUsername=os.getenv("DB_USER"),
    MasterUserPassword=os.getenv("DB_PASSWORD"),
    PubliclyAccessible=True
)

print("Esperando a que la instancia esté disponible (tarda unos minutos)...")
waiter = rds.get_waiter('db_instance_available')
waiter.wait(DBInstanceIdentifier=instance_id)

info = rds.describe_db_instances(DBInstanceIdentifier=instance_id)
endpoint = info['DBInstances'][0]['Endpoint']['Address']

print(f"Instancia disponible. Agrega esto a tu .env:\nRDS_ENDPOINT=\"{endpoint}\"")