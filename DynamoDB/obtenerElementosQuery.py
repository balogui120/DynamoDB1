from DynamoDB.conectarse import conectarseDynamoDBResource
import os 
from boto3.dynamodb.conditions import Key

dynamodb = conectarseDynamoDBResource()

tabla = dynamodb.Table(os.getenv("TABLA_ROLES"))
respuesta = tabla.query(
    KeyConditionExpression=Key('id_rol').eq('R001'),
    IndexName='NombreRolIndex',              # Nombre del LSI
    ScanIndexForward=True                 # True = ascendente, False = descendente
)

perfiles = respuesta['Items']
for perfil in perfiles:
    print(perfil)

tabla_alimento = dynamodb.Table(os.getenv("TABLA_ALIMENTO"))    
respuesta = tabla_alimento.query(
    IndexName='NombreAlimentoIndex',        # Nombre del GSI
    KeyConditionExpression=Key('nombre_alimento').eq('Avena')
)

alimentos = respuesta['Items']
for alimento in alimentos:
    print(alimento)