# DynamoDB + RDS (AWS) — Stop Bullying

Proyecto de la tarea: replica la base de datos en AWS usando **RDS (MariaDB)** y **DynamoDB**, con scripts de gestión y un orquestador para ejecutar la demo paso a paso.

## Estructura

- `DynamoDB/` — conexión y scripts de DynamoDB (crear tablas/índices, insertar, obtener, actualizar, eliminar, scan, filtros, PartiQL).
- `RDS/` — conexión y scripts de RDS (crear instancia, crear BD/tablas, poblar, consultas JSON).
- `generarJSON.py` — genera `resultado.json` unificando datos filtrados de DynamoDB y RDS.
- `main.py` — orquestador: ejecuta toda la demo paso a paso explicando cada acción.
- `resultados/` — salidas JSON de las consultas RDS.
- `.env.plantilla` — plantilla de variables de entorno.

## Requisitos

- Python 3.10+ y una cuenta de AWS (credenciales con acceso a RDS y DynamoDB).
- Región por defecto en la plantilla: `us-east-1`.

## 1. Montar el entorno

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Configurar credenciales

```bash
cp .env.plantilla .env
```

Edita `.env` y rellena:

- `ACCESS_KEY`, `SECRET_KEY`, `SESSION_TOKEN`, `REGION`.
- RDS: `INSTANCE_ID`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`. (`RDS_ENDPOINT` puede dejarse vacío: `RDS/crearRDS.py` lo muestra al crear la instancia).
- DynamoDB: `TABLA_ROLES`, `TABLA_INSTITUTOS`, `TABLA_CATEGORIAS` (nombres de las tablas).

> Nota: `.env` está en `.gitignore`; no subas credenciales.

## 3. Ejecutar la demo completa (paso a paso)

Desde la raíz del proyecto (con el venv activo):

```bash
python main.py
```

El orquestador ejecuta en orden y muestra qué hace cada paso y su resultado:

- **RDS**: crear instancia → crear BD/tablas → poblar → 3 consultas (JSON en `resultados/`) → mostrar tablas.
- **DynamoDB**: crear 3 tablas (sin índice / LSI / GSI) → insertar registros → obtener 1 por tabla → actualizar 1 por tabla → eliminar 1 por tabla (condicional; en la global se localiza por el GSI y se borra por clave con condición) → obtener todos → scan con filtro (la global usa el GSI) → varios filtros por tabla → PartiQL por tabla → query por clave/índices.
- **Unificado**: genera `resultado.json` con datos filtrados de ambas bases.

Opciones útiles:

```bash
python main.py --sin-crear-rds   # usa una instancia RDS ya existente
python main.py --solo-rds        # solo la parte de RDS
python main.py --solo-dynamodb   # solo la parte de DynamoDB
```

## 4. Ejecutar scripts individuales

RDS (desde `RDS/`, o ajustando el cwd):

```bash
python RDS/crearRDS.py      # crea la instancia y muestra el endpoint
python RDS/crearBD.py       # crea BD y tablas
python RDS/poblar_BD.py     # inserta datos
python RDS/consultas.py     # 3 consultas -> JSON en resultados/
python RDS/mostrarTablas.py
```

DynamoDB (como módulo, desde la raíz):

```bash
python -m DynamoDB.crearTabla
python -m DynamoDB.crearIndiceLocal
python -m DynamoDB.crearIndiceGobal
python -m DynamoDB.crearElementos
python -m DynamoDB.crearElementosIndiceLocal
python -m DynamoDB.crearElementosIndiceGlobal
python -m DynamoDB.obtenerUnElemento
python -m DynamoDB.actualizarElemento
python -m DynamoDB.eliminarElemento
python -m DynamoDB.obtenerTodos
python -m DynamoDB.scanFiltrado
python -m DynamoDB.filtrosMultiples
python -m DynamoDB.obtenerElementosPartiQL
python -m DynamoDB.obtenerElementosQuery
```

JSON unificado:

```bash
python generarJSON.py
```

## 5. Dejar el entorno limpio (para repetir la demo desde cero)

```bash
python main.py --limpiar
```

Esto elimina las tablas de DynamoDB, hace `DROP` de la base de datos y **borra la instancia RDS** (sin snapshot). Es lento/costoso, pero permite mostrar la creación de la instancia en persona. Después se puede volver a lanzar `python main.py`.

Limpieza por partes:

```bash
python -m DynamoDB.eliminarTablas   # solo tablas DynamoDB
python RDS/eliminarBD.py             # solo la base de datos
python RDS/eliminarRDS.py            # solo la instancia RDS
```

## Notas sobre el esquema

- `roles` (sin índices): PK `id_rol` (S).
- `institutos` (LSI): PK `provincia` (S), SK `id_instituto` (S), LSI `LocalidadIndex` (SK `localidad`).
- `categorias_acoso` (GSI): PK `id_categoria` (S), GSI `NombreCategoriaIndex` (PK `nombre_categoria`).
