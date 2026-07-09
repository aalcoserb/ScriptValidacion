import re
import pandas as pd
from collections import defaultdict

print("=" * 80)
print("EXTRAYENDO TABLA DESTINO Y CAMPO DESTINO DEL SQL")
print("=" * 80)

# Leer el SQL
try:
    with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='utf-8') as f:
        contenido_sql = f.read()
except UnicodeDecodeError:
    with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='latin-1') as f:
        contenido_sql = f.read()

# Diccionario para almacenar la información extraída
# Estructura: {(TABLA_DESTINO, CAMPO_DESTINO): [lista de tablas/campos origen asociados]}
mapeo_destino_origen = defaultdict(list)

# Extraer todos los INSERT INTO statements con sus columnas
# Patrón: INSERT INTO SISNPPA2.TABLA (...) VALUES(...)
patron_insert = r"INSERT\s+INTO\s+(?:SISNPPA2\.)?(\w+)\s*\((.*?)\)\s+VALUES"

matches = re.finditer(patron_insert, contenido_sql, re.IGNORECASE | re.DOTALL)

tabla_campos_destino = set()

for match in matches:
    tabla_destino = match.group(1).strip().upper()
    columnas_str = match.group(2).strip()
    
    # Dividir por comas (cuidando posibles espacios)
    campos_destino = [c.strip() for c in columnas_str.split(',')]
    
    for campo in campos_destino:
        tabla_campos_destino.add((tabla_destino, campo.upper()))

print(f"\n[OK] Se encontraron {len(tabla_campos_destino)} combinaciones TABLA_DESTINO.CAMPO_DESTINO\n")

# Mostrar primeras 30
print("Primeras 30 combinaciones TABLA_DESTINO.CAMPO_DESTINO:")
print("-" * 80)
for i, (tabla, campo) in enumerate(sorted(tabla_campos_destino)[:30]):
    print(f"{i+1:3}. {tabla:40} -> {campo}")

print("\n" + "=" * 80)
print("CREAR CSV CON MAPEO DESTINO")
print("=" * 80)

# Crear DataFrame con toda la información
data_destino = []
for tabla_destino, campo_destino in sorted(tabla_campos_destino):
    data_destino.append({
        'TABLA_DESTINO': tabla_destino,
        'CAMPO_DESTINO': campo_destino,
        'TABLA_ORIGEN': '',  # Será llenado después
        'CAMPO_ORIGEN': ''   # Será llenado después
    })

df_destino = pd.DataFrame(data_destino)

# Guardar a CSV para análisis
df_destino.to_csv('mapeo_destino_extraido_del_sql.csv', index=False, encoding='utf-8')
print(f"\n[OK] Archivo guardado: mapeo_destino_extraido_del_sql.csv")
print(f"   Total de registros: {len(df_destino)}")

# Mostrar resumen por tabla destino
print("\n" + "="*80)
print("RESUMEN POR TABLA DESTINO")
print("=" * 80)
resumen = df_destino.groupby('TABLA_DESTINO').size().sort_values(ascending=False)
for tabla, cantidad in resumen.items():
    print(f"{tabla:40} -> {cantidad:3} campos")
