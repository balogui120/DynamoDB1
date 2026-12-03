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
    region_name=os.getenv("REGION"))

    client = session.client('rds')

    return client

def conectarseBD():
    return mysql.connector.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("INSTANCE_ID"),
        database=os.getenv("DB_NAME")
    )

print(ConnectRDS().describe_db_instances())