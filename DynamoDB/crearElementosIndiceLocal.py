from DynamoDB.conectarse import conectarseDynamoDBResource
from DynamoDB.mostrarElementos import mostrarElementosTabla
import os


def crear_elementos_institutos():
    dynamodb = conectarseDynamoDBResource()
    tabla = dynamodb.Table(os.getenv("TABLA_INSTITUTOS"))

    institutos = [
        {
            'id_instituto': '1',
            'nombre': 'IES Sierra de la Vega',
            'localidad': 'Sevilla',
            'provincia': 'Sevilla',
            'email_contacto': 'sierravega@educacion.es',
            'fecha_registro': '2024-01-15'
        },
        {
            'id_instituto': '2',
            'nombre': 'IES Almenara',
            'localidad': 'Dos Hermanas',
            'provincia': 'Sevilla',
            'email_contacto': 'almenara@educacion.es',
            'fecha_registro': '2024-02-20'
        },
        {
            'id_instituto': '3',
            'nombre': 'IES Mar Mediterráneo',
            'localidad': 'Málaga',
            'provincia': 'Málaga',
            'email_contacto': 'mediterraneo@educacion.es',
            'fecha_registro': '2024-03-05'
        },
        {
            'id_instituto': '4',
            'nombre': 'IES Guadalquivir',
            'localidad': 'Córdoba',
            'provincia': 'Córdoba',
            'email_contacto': 'guadalquivir@educacion.es',
            'fecha_registro': '2024-04-10'
        },
        {
            'id_instituto': '5',
            'nombre': 'IES Los Olivos',
            'localidad': 'Granada',
            'provincia': 'Granada',
            'email_contacto': 'losolivos@educacion.es',
            'fecha_registro': '2024-05-02'
        },
    ]

    for instituto in institutos:
        tabla.put_item(Item=instituto)

    print(f"Insertados {len(institutos)} registros en '{tabla.name}'.")
    mostrarElementosTabla(tabla)


if __name__ == "__main__":
    crear_elementos_institutos()
