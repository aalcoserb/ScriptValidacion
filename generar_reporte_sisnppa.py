import re
import pandas as pd
from collections import defaultdict

# Cargar mapeos desde ParametroFinal.xlsx
df = pd.read_excel('ParametroFinal.xlsx')
# Normalizar
for col in ['TABLA_ORIGEN','CAMPO_ORIGEN','TABLA_DESTINO','CAMPO_DESTINO']:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip()
    else:
        df[col] = ''

# Crear diccionarios de mapeo
column_map = {}  # (TABLA_ORIGEN_upper, CAMPO_ORIGEN_upper) -> (TABLA_DESTINO, CAMPO_DESTINO)
table_map = {}   # TABLA_ORIGEN_upper -> TABLA_DESTINO (first occurrence)

for _, row in df.iterrows():
    t_or = str(row.get('TABLA_ORIGEN','')).strip().upper()
    c_or = str(row.get('CAMPO_ORIGEN','')).strip().upper()
    t_dest = str(row.get('TABLA_DESTINO','')).strip()
    c_dest = str(row.get('CAMPO_DESTINO','')).strip()
    if t_or and c_or and t_dest and c_dest and t_or != 'NAN':
        column_map[(t_or, c_or)] = (t_dest, c_dest)
        if t_or not in table_map and t_dest and t_dest.upper() != 'NAN':
            table_map[t_or] = t_dest

# Leer reporte antiguo
with open('ReporteAntiguo.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

# Extraer alias -> tabla origen antes de reemplazos
alias_to_table = {}

# Regex para FROM/JOIN y sus alias (captura FROM/JOIN, schema.optional.table, alias opt)
pattern = re.compile(r"\b(FROM|JOIN)\s+((?:\w+\.)?\w+)(?:\s+(?:AS\s+)?(\w+))", flags=re.IGNORECASE)

for m in pattern.finditer(sql):
    full_table = m.group(2)  # maybe with schema
    alias = m.group(3)
    # Extraer nombre de tabla sin schema
    table_name = full_table.split('.')[-1].upper()
    if alias:
        alias_to_table[alias] = table_name
    else:
        # when no alias, also map table name to itself so qualified references like TABLE.COL will be caught
        alias_to_table[table_name] = table_name

# Función para reemplazar la tabla en FROM/JOIN
def replace_table_match(m):
    keyword = m.group(1)
    full_table = m.group(2)
    alias = m.group(3) or ''
    table_name = full_table.split('.')[-1].upper()
    dest = None
    if table_name in table_map:
        dest = table_map[table_name]
    else:
        # heuristic: cambiar prefijo SID_ por SPA_
        if table_name.startswith('SID_'):
            dest = 'SPA_' + table_name[len('SID_'):]
    if dest:
        new_table = 'SISNPPA2.' + dest
    else:
        new_table = full_table
    if alias:
        return f"{keyword} {new_table} {alias}"
    else:
        return f"{keyword} {new_table}"

# Aplicar reemplazo de tablas en FROM/JOIN
sql_transformed = pattern.sub(replace_table_match, sql)

# Actualizar alias_to_table para reflejar destinos (map alias to original origin table uppercase)
# We need alias->ORIG_TABLE to map columns; earlier alias_to_table holds origin table, so keep it.

# Reemplazo de columnas cualificadas: alias.COLUMN -> alias.DEST_COLUMN si existe mapeo
# Construir un regex que capture alias.column where alias is word
col_pattern = re.compile(r"\b(\w+)\.(\w+)\b")


def col_replacer(m):
    alias = m.group(1)
    col = m.group(2)
    orig_table = alias_to_table.get(alias)
    if not orig_table:
        # maybe alias is actually a table name (no alias case), try using alias as table
        orig_table = alias.upper()
    key = (orig_table.upper(), col.upper())
    if key in column_map:
        dest_table, dest_col = column_map[key]
        # keep the same qualifier (alias) but replace column name
        return f"{alias}.{dest_col}"
    else:
        return m.group(0)

sql_transformed = col_pattern.sub(col_replacer, sql_transformed)

# Guardar resultado
with open('Reporte_SISNPPA.sql', 'w', encoding='utf-8') as f:
    f.write(sql_transformed)

print('Reporte_SISNPPA.sql generado (primer pase).')
print(f'Tablas con mapeo detectadas: {len(table_map)}')
print(f'Columnas con mapeo detectadas: {len(column_map)}')
