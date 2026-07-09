import re
import pandas as pd

sql_path = 'Reporte_SISNPPA.sql'
out_path = 'Reporte_SISNPPA_fixed.sql'
report_path = 'cambios_parametros.txt'

# Load mapping
df = pd.read_excel('ParametroFinal.xlsx', dtype=str)
df_columns = [c.strip() for c in df.columns]
df.columns = df_columns

# Normalize
for c in ['IDE_PARAMETRO','TABLA_DESTINO','CAMPO_DESTINO','TABLA_ORIGEN','CAMPO_ORIGEN']:
    if c in df.columns:
        df[c] = df[c].fillna('').astype(str).str.strip()

# Read SQL
with open(sql_path,'r',encoding='utf-8') as f:
    sql = f.read()

# Build alias -> table map
alias_map = {}
for m in re.finditer(r"\b(FROM|JOIN)\s+((?:\w+\.)?\w+)(?:\s+(?:AS\s+)?(\w+))", sql, flags=re.IGNORECASE):
    tbl = m.group(2).split('.')[-1].upper()
    alias = m.group(3)
    if alias:
        alias_map[alias] = tbl
    else:
        alias_map[tbl] = tbl

report = []
report.append('Replacements report')
report.append('='*60)

# Find PARAMETRODET joins
pattern = re.compile(r"(LEFT\s+OUTER\s+JOIN|JOIN|INNER\s+JOIN)\s+SISNPPA2\.SPA_TG_PARAMETRODET\s+(\w+)\s+ON\s+([^\n;]+)", flags=re.IGNORECASE)

replacements = 0
unmapped = []

for m in list(pattern.finditer(sql)):
    full = m.group(0)
    join_type = m.group(1)
    p_alias = m.group(2)
    on_clause = m.group(3)
    # try to find pattern: <p_alias>.IDE_PARAMETRODET = <src_alias>.<src_col> AND <p_alias>.IDE_PARAMETRO = <num>
    r = re.search(rf"{re.escape(p_alias)}\.IDE_PARAMETRODET\s*=\s*(\w+\.\w+)\s+AND\s+{re.escape(p_alias)}\.IDE_PARAMETRO\s*=\s*(\d+)", on_clause, flags=re.IGNORECASE)
    if not r:
        r = re.search(rf"(\w+\.\w+)\s*=\s*{re.escape(p_alias)}\.IDE_PARAMETRODET\s+AND\s+{re.escape(p_alias)}\.IDE_PARAMETRO\s*=\s*(\d+)", on_clause, flags=re.IGNORECASE)
        if r:
            src_col = r.group(1)
            ide_param = r.group(2)
        else:
            report.append(f'Could not parse ON clause for join alias {p_alias}: "{on_clause.strip()}"')
            continue
    else:
        src_col = r.group(1)
        ide_param = r.group(2)

    src_alias, src_field = src_col.split('.')
    src_alias = src_alias.strip()
    src_field = src_field.strip()
    ide_param = ide_param.strip()

    # Find mapping rows for this IDE_PARAMETRO
    rows = df[df['IDE_PARAMETRO']==ide_param]
    # Prefer mapping where TABLA_DESTINO equals alias_map[src_alias]
    chosen = None
    if not rows.empty:
        # try exact match to src alias table
        src_table = alias_map.get(src_alias, '').upper()
        for _, row in rows.iterrows():
            td = row.get('TABLA_DESTINO','').strip().upper()
            cd = row.get('CAMPO_DESTINO','').strip()
            if td and cd and td==src_table:
                chosen = (td, cd)
                break
        # fallback: pick first row with non-empty destino
        if not chosen:
            for _, row in rows.iterrows():
                td = row.get('TABLA_DESTINO','').strip()
                cd = row.get('CAMPO_DESTINO','').strip()
                if td and cd and td.upper()!='NAN':
                    chosen = (td.upper(), cd)
                    break
    if chosen:
        td, cd = chosen
        # Replace references to p_alias.<col> with src_alias.<cd>
        # create regex to replace occurrences like p_alias.TXT_NOMBRE or p_alias.TXT_VALOR etc.
        before_count = len(re.findall(rf"\b{p_alias}\.\w+\b", sql))
        sql = re.sub(rf"\b{p_alias}\.\w+\b", f"{src_alias}.{cd}", sql)
        after_count = len(re.findall(rf"\b{p_alias}\.\w+\b", sql))
        # Remove the join clause from SQL
        sql = sql.replace(full, f"-- {full}  -- Removed, mapped to {src_alias}.{cd}")
        replacements += 1
        report.append(f'Replaced join {p_alias} (IDE_PARAMETRO={ide_param}) with direct field {src_alias}.{cd} (dest table {td}) — replaced {before_count-after_count} occurrences')
    else:
        unmapped.append((p_alias, ide_param, src_alias, src_field))
        report.append(f'No mapping found for IDE_PARAMETRO={ide_param} (join alias {p_alias}); left join untouched; check SISDATCOM or ParametroFinal.')

# Save modified SQL
with open(out_path,'w',encoding='utf-8') as f:
    f.write(sql)

report.append('\nSummary:')
report.append(f'  Joins processed: {len(list(pattern.finditer(open(sql_path).read())))}')
report.append(f'  Joins replaced: {replacements}')
report.append(f'  Joins unmapped: {len(unmapped)}')
if unmapped:
    report.append('  Unmapped details:')
    for p_alias, ide_param, src_alias, src_field in unmapped:
        report.append(f'    alias={p_alias}, IDE_PARAMETRO={ide_param}, source={src_alias}.{src_field}')

with open(report_path,'w',encoding='utf-8') as f:
    f.write('\n'.join(report))

print('Replacement complete. See', out_path, 'and', report_path)
