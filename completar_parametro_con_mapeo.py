import pandas as pd
from collections import defaultdict
import sys

print("="*80)
print("COMPLETANDO ParametroFinal.xlsx CON MAPEO DE CAMPOS")
print("="*80)

# 1. Leer el Plan de Migracion - Hoja de Mapeo de Campos
print("\n1. Leyendo Plan final de Migracion.xlsx - Hoja '4. Mapeo de Campos'...")
df_mapeo_plan = pd.read_excel('Plan final de Migracion.xlsx', sheet_name='4. Mapeo de Campos', skiprows=2)

# Limpiar nombres de columnas
df_mapeo_plan.columns = df_mapeo_plan.columns.str.strip()

print(f"   Total de registros en mapeo: {len(df_mapeo_plan)}")
print(f"   Columnas: {list(df_mapeo_plan.columns)}")

# Renombrar columnas para facilitar el trabajo
column_mapping = {
    'Tabla Origen': 'TABLA_ORIGEN',
    'Campo Origen': 'CAMPO_ORIGEN',
    'Tabla Destino': 'TABLA_DESTINO',
    'Campo Destino': 'CAMPO_DESTINO',
}

for old, new in column_mapping.items():
    if old in df_mapeo_plan.columns:
        df_mapeo_plan.rename(columns={old: new}, inplace=True)

# Filtrar solo registros que NO tienen NaN en campos origen y que van a migrar
df_mapeo_plan = df_mapeo_plan.dropna(subset=['TABLA_ORIGEN', 'CAMPO_ORIGEN'])
df_mapeo_plan = df_mapeo_plan[df_mapeo_plan['TABLA_DESTINO'].notna()]

print(f"   Registros validos (con destino): {len(df_mapeo_plan)}\n")

# Crear indice de busqueda rapida
# Clave: (TABLA_ORIGEN, CAMPO_ORIGEN) -> Lista de (TABLA_DESTINO, CAMPO_DESTINO)
mapeo_dict = defaultdict(list)

for idx, row in df_mapeo_plan.iterrows():
    tabla_origen = str(row.get('TABLA_ORIGEN', '')).strip().upper()
    campo_origen = str(row.get('CAMPO_ORIGEN', '')).strip().upper()
    tabla_destino = str(row.get('TABLA_DESTINO', '')).strip()
    campo_destino = str(row.get('CAMPO_DESTINO', '')).strip()
    
    if tabla_origen and campo_origen and tabla_destino and campo_destino:
        mapeo_dict[(tabla_origen, campo_origen)].append((tabla_destino, campo_destino))

print(f"2. Indice de mapeo creado: {len(mapeo_dict)} pares unico origen -> destino(s)")

# 2. Leer el archivo ParametroFinal.xlsx
print("\n3. Leyendo ParametroFinal.xlsx...")
df_parametro = pd.read_excel('ParametroFinal.xlsx')
df_parametro.columns = df_parametro.columns.str.strip()

# Convertir columnas de destino a string para permitir asignacion
df_parametro['TABLA_DESTINO'] = df_parametro['TABLA_DESTINO'].astype(str)
df_parametro['CAMPO_DESTINO'] = df_parametro['CAMPO_DESTINO'].astype(str)

print(f"   Total de filas: {len(df_parametro)}")
print(f"   Columnas: {list(df_parametro.columns)}")

# 3. Buscar coincidencias y completar TABLA_DESTINO y CAMPO_DESTINO
print("\n4. Buscando coincidencias en mapeo...")

filas_nuevas = []
registros_actualizados = 0
registros_con_multiples_destinos = 0

for idx, row in df_parametro.iterrows():
    tabla_origen = str(row.get('TABLA_ORIGEN', '')).strip().upper()
    campo_origen = str(row.get('CAMPO_ORIGEN', '')).strip().upper()
    
    # Buscar en el mapeo
    if (tabla_origen, campo_origen) in mapeo_dict:
        destinos = mapeo_dict[(tabla_origen, campo_origen)]
        
        # Actualizar la fila actual con el primer destino
        df_parametro.loc[idx, 'TABLA_DESTINO'] = destinos[0][0]
        df_parametro.loc[idx, 'CAMPO_DESTINO'] = destinos[0][1]
        registros_actualizados += 1
        
        # Si hay multiples destinos, crear filas adicionales
        if len(destinos) > 1:
            registros_con_multiples_destinos += 1
            for tabla_dest, campo_dest in destinos[1:]:
                fila_nueva = row.copy()
                fila_nueva['TABLA_DESTINO'] = tabla_dest
                fila_nueva['CAMPO_DESTINO'] = campo_dest
                filas_nuevas.append(fila_nueva)

# Agregar filas nuevas
if filas_nuevas:
    df_nuevas = pd.DataFrame(filas_nuevas)
    df_parametro = pd.concat([df_parametro, df_nuevas], ignore_index=True)
    print(f"   Se agregaron {len(filas_nuevas)} filas nuevas por multiples destinos")

print(f"\n5. Resultados:")
print(f"   - Registros actualizados con destino: {registros_actualizados}")
print(f"   - Registros con multiples destinos: {registros_con_multiples_destinos}")
print(f"   - Filas nuevas agregadas: {len(filas_nuevas)}")
print(f"   - Total de filas en ParametroFinal actualizado: {len(df_parametro)}")

# 6. Guardar resultado
print(f"\n6. Guardando ParametroFinal.xlsx actualizado...")
df_parametro.to_excel('ParametroFinal.xlsx', index=False)

print("\nResumen de TABLA_DESTINO y CAMPO_DESTINO completados:")
print(f"   - TABLA_DESTINO completado: {df_parametro['TABLA_DESTINO'].notna().sum()} registros")
print(f"   - CAMPO_DESTINO completado: {df_parametro['CAMPO_DESTINO'].notna().sum()} registros")

# Mostrar un resumen por tabla destino
print("\nResumen por TABLA_DESTINO:")
resumen_tablas = df_parametro[df_parametro['TABLA_DESTINO'].notna()].groupby('TABLA_DESTINO').size()
for tabla, cantidad in resumen_tablas.sort_values(ascending=False).items():
    print(f"  {tabla:45} -> {cantidad:3} campos")

print("\n" + "="*80)
print("PROCESO COMPLETADO EXITOSAMENTE")
print("="*80)
