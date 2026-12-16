import argparse
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable


def run_step(titulo, descripcion, cmd, cwd=BASE_DIR):
    print("\n" + "=" * 70)
    print(f"PASO: {titulo}")
    print(f"Qué hace: {descripcion}")
    print(f"Comando: {' '.join(cmd)}")
    print("-" * 70)
    env = os.environ.copy()
    env["PYTHONPATH"] = BASE_DIR + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(cmd, cwd=cwd, env=env)
    if result.returncode != 0:
        raise SystemExit(f"[ERROR] El paso '{titulo}' falló con código {result.returncode}.")
    print(f"[OK] {titulo} completado.")


def run_step_allow_fail(titulo, descripcion, cmd, cwd=BASE_DIR):
    print("\n" + "=" * 70)
    print(f"PASO: {titulo}")
    print(f"Qué hace: {descripcion}")
    print(f"Comando: {' '.join(cmd)}")
    print("-" * 70)
    env = os.environ.copy()
    env["PYTHONPATH"] = BASE_DIR + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(cmd, cwd=cwd, env=env)
    if result.returncode != 0:
        print(f"[AVISO] '{titulo}' terminó con código {result.returncode} (se continúa).")
    else:
        print(f"[OK] {titulo} completado.")


def limpieza_total():
    print("\n*** LIMPIEZA TOTAL DEL ENTORNO (DynamoDB + RDS BD + instancia RDS) ***")
    print("Esto borra las tablas DynamoDB, la base de datos y la instancia RDS para poder recrearla en la demo.")
    run_step_allow_fail(
        "DynamoDB - Eliminar todas las tablas",
        "Elimina las tablas roles, institutos y categorias_acoso de DynamoDB (si existen).",
        [PY, "-m", "DynamoDB.eliminarTablas"],
    )
    run_step_allow_fail(
        "RDS - Eliminar base de datos",
        "Hace DROP DATABASE IF EXISTS sobre la BD del .env para dejar limpio el servidor.",
        [PY, "eliminarBD.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )
    run_step(
        "RDS - Eliminar instancia RDS",
        "Elimina la instancia RDS (sin snapshot). Es costoso/lento, pero permite ver su creación en persona.",
        [PY, "eliminarRDS.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )
    print("\nLimpieza total completada. Entorno listo para la demo desde cero.")


def demo_dynamodb():
    run_step(
        "DynamoDB 1 - Crear tabla sin índices (roles)",
        "Crea la tabla 'roles' con clave de partición id_rol, sin índices locales ni globales.",
        [PY, "-m", "DynamoDB.crearTabla"],
    )
    run_step(
        "DynamoDB 2 - Crear tabla con Índice Local (institutos)",
        "Crea la tabla 'institutos' (PK provincia, SK id_instituto) con LSI LocalidadIndex.",
        [PY, "-m", "DynamoDB.crearIndiceLocal"],
    )
    run_step(
        "DynamoDB 3 - Crear tabla con Índice Global (categorias_acoso)",
        "Crea la tabla 'categorias_acoso' (PK id_categoria) con GSI NombreCategoriaIndex.",
        [PY, "-m", "DynamoDB.crearIndiceGobal"],
    )
    run_step(
        "DynamoDB 4 - Insertar registros (roles, sin índice)",
        "Inserta 4 registros de ejemplo en la tabla roles.",
        [PY, "-m", "DynamoDB.crearElementos"],
    )
    run_step(
        "DynamoDB 5 - Insertar registros (institutos, LSI)",
        "Inserta 5 registros de ejemplo en la tabla institutos.",
        [PY, "-m", "DynamoDB.crearElementosIndiceLocal"],
    )
    run_step(
        "DynamoDB 6 - Insertar registros (categorias_acoso, GSI)",
        "Inserta 5 registros de ejemplo en la tabla categorias_acoso.",
        [PY, "-m", "DynamoDB.crearElementosIndiceGlobal"],
    )
    run_step(
        "DynamoDB 7 - Obtener un registro de cada tabla",
        "Hace get_item por clave primaria en roles, institutos y categorias_acoso.",
        [PY, "-m", "DynamoDB.obtenerUnElemento"],
    )
    run_step(
        "DynamoDB 8 - Actualizar un registro de cada tabla",
        "Actualiza (update_item) un atributo en un registro de cada tabla y muestra el resultado.",
        [PY, "-m", "DynamoDB.actualizarElemento"],
    )
    run_step(
        "DynamoDB 9 - Eliminar un registro de cada tabla (borrado condicional)",
        "Elimina un registro por tabla con ConditionExpression; en la global se localiza por el GSI y se borra por clave con condición.",
        [PY, "-m", "DynamoDB.eliminarElemento"],
    )
    run_step(
        "DynamoDB 10 - Obtener todos los registros de cada tabla",
        "Recorre (scan) y muestra todos los registros actuales de cada tabla.",
        [PY, "-m", "DynamoDB.obtenerTodos"],
    )
    run_step(
        "DynamoDB 11 - Scan con filtro por tabla (global usa el índice global)",
        "Scan filtrado en cada tabla; en categorias_acoso se hace scan sobre el GSI NombreCategoriaIndex.",
        [PY, "-m", "DynamoDB.scanFiltrado"],
    )
    run_step(
        "DynamoDB 12 - Varios filtros aplicados en cada tabla",
        "Obtiene conjuntos de datos aplicando múltiples condiciones de filtro en cada tabla.",
        [PY, "-m", "DynamoDB.filtrosMultiples"],
    )
    run_step(
        "DynamoDB 13 - Consultas PartiQL en cada tabla",
        "Ejecuta sentencias PartiQL (SELECT) sobre roles, institutos y categorias_acoso.",
        [PY, "-m", "DynamoDB.obtenerElementosPartiQL"],
    )
    run_step(
        "DynamoDB 14 - Consultas Query (clave y índices)",
        "Ejecuta query por clave en roles, por clave/LSI en institutos y por GSI en categorias_acoso.",
        [PY, "-m", "DynamoDB.obtenerElementosQuery"],
    )


def demo_rds():
    run_step(
        "RDS 1 - Crear instancia RDS (MariaDB)",
        "Crea la instancia RDS en AWS y espera a que esté disponible (tarda unos minutos).",
        [PY, "crearRDS.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )
    run_step(
        "RDS 2 - Crear base de datos y tablas",
        "Crea la base de datos y las tablas INSTITUTOS, ROLES y CATEGORIAS_ACOSO.",
        [PY, "crearBD.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )
    run_step(
        "RDS 3 - Poblar la base de datos",
        "Inserta datos de ejemplo en las 3 tablas de RDS.",
        [PY, "poblar_BD.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )
    run_step(
        "RDS 4 - 3 consultas con salida JSON",
        "Ejecuta 3 consultas (institutos por provincia, roles, categorías) y guarda JSON en resultados/.",
        [PY, "consultas.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )
    run_step(
        "RDS 5 - Mostrar tablas",
        "Lista las tablas existentes en la base de datos RDS.",
        [PY, "mostrarTablas.py"],
        cwd=os.path.join(BASE_DIR, "RDS"),
    )


def demo_unificado():
    run_step(
        "UNIFICADO - JSON único (DynamoDB + RDS con filtros)",
        "Obtiene datos filtrados de DynamoDB y de RDS y genera 'resultado.json' unificado.",
        [PY, "generarJSON.py"],
        cwd=BASE_DIR,
    )


def main():
    parser = argparse.ArgumentParser(description="Ejecuta la demo completa (RDS + DynamoDB) paso a paso.")
    parser.add_argument("--limpiar", action="store_true", help="Borra tablas DynamoDB, la BD y la instancia RDS y sale.")
    parser.add_argument("--solo-dynamodb", action="store_true", help="Ejecuta solo la parte de DynamoDB.")
    parser.add_argument("--solo-rds", action="store_true", help="Ejecuta solo la parte de RDS.")
    parser.add_argument("--sin-crear-rds", action="store_true", help="Omite la creación de la instancia RDS (usa una ya existente).")
    args = parser.parse_args()

    if args.limpiar:
        limpieza_total()
        return

    print("== DEMO COMPLETA: RDS + DynamoDB ==")
    print("Cada paso indica qué se ejecuta y muestra su resultado.\n")

    if not args.solo_dynamodb:
        if not args.sin_crear_rds:
            run_step(
                "RDS 1 - Crear instancia RDS (MariaDB)",
                "Crea la instancia RDS en AWS y espera a que esté disponible (tarda unos minutos).",
                [PY, "crearRDS.py"],
                cwd=os.path.join(BASE_DIR, "RDS"),
            )
        else:
            print("AVISO: se omite la creación de la instancia RDS (--sin-crear-rds).")
        run_step("RDS 2 - Crear base de datos y tablas", "Crea la base de datos y las tablas INSTITUTOS, ROLES y CATEGORIAS_ACOSO.", [PY, "crearBD.py"], cwd=os.path.join(BASE_DIR, "RDS"))
        run_step("RDS 3 - Poblar la base de datos", "Inserta datos de ejemplo en las 3 tablas de RDS.", [PY, "poblar_BD.py"], cwd=os.path.join(BASE_DIR, "RDS"))
        run_step("RDS 4 - 3 consultas con salida JSON", "Ejecuta 3 consultas (institutos por provincia, roles, categorías) y guarda JSON en resultados/.", [PY, "consultas.py"], cwd=os.path.join(BASE_DIR, "RDS"))
        run_step("RDS 5 - Mostrar tablas", "Lista las tablas existentes en la base de datos RDS.", [PY, "mostrarTablas.py"], cwd=os.path.join(BASE_DIR, "RDS"))

    if not args.solo_rds:
        demo_dynamodb()

    if not args.solo_dynamodb and not args.solo_rds:
        demo_unificado()

    print("\n" + "=" * 70)
    print("DEMO COMPLETADA SIN ERRORES.")


if __name__ == "__main__":
    main()
