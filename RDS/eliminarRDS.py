import os
import sys

from botocore.exceptions import ClientError
from dotenv import load_dotenv

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from RDS.conectarse import ConnectRDS
except ModuleNotFoundError:
    from conectarse import ConnectRDS

load_dotenv()


def eliminar_instancia_rds():
    rds = ConnectRDS()
    instance_id = os.getenv("INSTANCE_ID")
    if not instance_id:
        raise SystemExit("INSTANCE_ID no está definido en el entorno/.env")

    print(f"Eliminando instancia RDS '{instance_id}' (sin snapshot final)...")
    try:
        rds.delete_db_instance(
            DBInstanceIdentifier=instance_id,
            SkipFinalSnapshot=True,
            DeleteAutomatedBackups=True,
        )
    except ClientError as e:
        code = e.response.get('Error', {}).get('Code')
        if code == 'DBInstanceNotFound':
            print(f"La instancia '{instance_id}' no existe, se omite.")
            return
        raise

    print("Esperando a que la instancia se elimine (puede tardar varios minutos)...")
    waiter = rds.get_waiter('db_instance_deleted')
    waiter.wait(DBInstanceIdentifier=instance_id)
    print(f"Instancia '{instance_id}' eliminada.")


if __name__ == "__main__":
    eliminar_instancia_rds()
