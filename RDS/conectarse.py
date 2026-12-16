import boto3
from dotenv import load_dotenv
import os
import mysql.connector

load_dotenv()


def ConnectRDS():
    session = boto3.session.Session(
        aws_access_key_id=os.getenv("ACCESS_KEY"),
        aws_secret_access_key=os.getenv("SECRET_KEY"),
        aws_session_token=os.getenv("SESSION_TOKEN"),
        region_name=os.getenv("REGION")
    )
    return session.client('rds')


def obtener_endpoint():
    endpoint = os.getenv("RDS_ENDPOINT")
    if not endpoint:
        rds = ConnectRDS()
        info = rds.describe_db_instances(DBInstanceIdentifier=os.getenv("INSTANCE_ID"))
        endpoint = info['DBInstances'][0]['Endpoint']['Address']
    return endpoint


def conectarseBD(database=None):
    # database=None -> usa DB_NAME del .env; database="" -> conecta sin seleccionar BD
    if database is None:
        database = os.getenv("DB_NAME")
    config = {
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": obtener_endpoint(),
    }
    if database:
        config["database"] = database
    return mysql.connector.connect(**config)
