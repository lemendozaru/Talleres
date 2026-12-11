import pandas as pd
import sqlite3
from pathlib import Path

# 1. Configuración: carpeta de los CSV y nombre de la base de datos
BASE_DIR = Path(__file__).parent.resolve()
base_datos = BASE_DIR / "movies.db"

# Diccionario: nombre de tabla -> nombre de archivo CSV
tablas = {
    "films": "films.csv",
    "people": "people.csv",
    "reviews": "reviews.csv",
    "roles": "roles.csv",
}

# 2. Crear la conexión (el archivo .db se crea automáticamente en la carpeta de los CSV)
conn = sqlite3.connect(base_datos)

# 3. Iterar sobre cada CSV y volcarlo a su tabla
for nombre_tabla, archivo_csv in tablas.items():
    ruta = BASE_DIR / archivo_csv
    print(f"Cargando {ruta} -> tabla '{nombre_tabla}'...")

    df = pd.read_csv(ruta)

    # if_exists="replace" sobrescribe la tabla si ya existía
    # index=False evita guardar el índice del DataFrame como columna
    df.to_sql(nombre_tabla, conn, if_exists="replace", index=False)

    print(f" {len(df)} filas, {len(df.columns)} columnas")

# 4. Cerrar la conexión
conn.close()
print(f"\nBase de datos '{base_datos}' creada con {len(tablas)} tablas.")
