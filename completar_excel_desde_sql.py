import re
import pandas as pd

# 1. Leer el Excel actual
print("📂 Leyendo archivo Excel...")
df_excel = pd.read_excel('ParametroFinal.xlsx')
df_excel.columns = df_excel.columns.str.strip()

# 2. Leer el archivo SQL
print("📂 Leyendo archivo SQL...")
with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='utf-8') as f:
    contenido_sql = f.read()

# 3. Extraer INSERT INTO SPA_TG_PARAMETRO con los valores
# Patrón para capturar: INSERT INTO SISNPPA2.SPA_TG_PARAMETRO (...) VALUES(...);
patron_spa_parametro = r"INSERT\s+INTO\s+(?:SISNPPA2\.)?SPA_TG_PARAMETRO\s*\((.*?)\)\s+VALUES\s*\((.*?)\);"

matches = re.finditer(patron_spa_parametro, contenido_sql, re.IGNORECASE | re.DOTALL)

# Diccionario para mapear columnas a índices
columnas_parametro = []
valores_parametro_dict = {}

for i, match in enumerate(matches):
    columnas_str = match.group(1).strip()
    valores_str = match.group(2).strip()
    
    if i == 0:  # Primera iteración, extraer nombres de columnas
        columnas_parametro = [c.strip() for c in columnas_str.split(',')]
    
    # Parsear los valores (considerando comillas simples)
    # Usar un patrón más flexible
    valores = []
    # Dividir por comas pero respetando strings entre comillas
    patron_valores = r"'([^']*)'"
    valores_en_comillas = re.findall(patron_valores, valores_str)
    
    # Reconstruir valores individuales
    parts = re.split(r",\s*", valores_str)
    valores_final = []
    
    for part in parts:
        part = part.strip()
        if part.startswith("'") and part.endswith("'"):
            valores_final.append(part.strip("'"))
        elif part == "NULL":
            valores_final.append(None)
        else:
            valores_final.append(part)
    
    if len(valores_final) == len(columnas_parametro):
        # Crear diccionario para esta fila
        row_dict = dict(zip(columnas_parametro, valores_final))
        if 'IDE_PARAMETRO' in row_dict:
            ide = row_dict.get('IDE_PARAMETRO')
            valores_parametro_dict[ide] = row_dict

# 4. Actualizar el Excel con TABLA_DESTINO y CAMPO_DESTINO
print("\n4. Actualizando Excel con información del SQL...")

for idx, row in df_excel.iterrows():
    ide_param = row.get('IDE_PARAMETRO')
    
    if ide_param in valores_parametro_dict:
        sql_data = valores_parametro_dict[ide_param]
        
        # Actualizar TABLA_DESTINO
        if 'TABLA_DESTINO' in sql_data and sql_data['TABLA_DESTINO']:
            df_excel.at[idx, 'TABLA_DESTINO'] = sql_data['TABLA_DESTINO']
        
        # Actualizar CAMPO_DESTINO
        if 'CAMPO_DESTINO' in sql_data and sql_data['CAMPO_DESTINO']:
            df_excel.at[idx, 'CAMPO_DESTINO'] = sql_data['CAMPO_DESTINO']

# 5. Guardar el Excel actualizado
print("\n5. Guardando Excel actualizado...")
df_excel.to_excel('ParametroFinal.xlsx', index=False)

print("\nExcel completado con exito!")
print(f"   Total de filas: {len(df_excel)}")
print(f"   TABLA_DESTINO completado: {df_excel['TABLA_DESTINO'].notna().sum()} registros")
print(f"   CAMPO_DESTINO completado: {df_excel['CAMPO_DESTINO'].notna().sum()} registros")
