import re
import pandas as pd
from collections import defaultdict

# Cargar ParametroFinal.xlsx
df = pd.read_excel('ParametroFinal.xlsx', dtype=str)
# Normalize columns
cols = [c.strip() for c in df.columns]
df.columns = cols

# Prepare mappings
# Map IDE_PARAMETRODET and IDE_PARAMETRO if present
param_det_map = {}
param_map = {}
for _, row in df.iterrows():
    ide_det = str(row.get('IDE_PARAMETRODET','')).strip()
    ide = str(row.get('IDE_PARAMETRO','')).strip()
    tabla_dest = str(row.get('TABLA_DESTINO','')).strip()
    campo_dest = str(row.get('CAMPO_DESTINO','')).strip()
    tabla_orig = str(row.get('TABLA_ORIGEN','')).strip().upper()
    campo_orig = str(row.get('CAMPO_ORIGEN','')).strip().upper()
    if ide_det and ide_det!='nan':
        param_det_map[ide_det] = (tabla_dest, campo_dest, tabla_orig, campo_orig)
    if ide and ide!='nan':
        param_map[ide] = (tabla_dest, campo_dest, tabla_orig, campo_orig)

# Map origin table+field -> dest
orig_field_map = {}
for _, row in df.iterrows():
    tabla_orig = str(row.get('TABLA_ORIGEN','')).strip().upper()
    campo_orig = str(row.get('CAMPO_ORIGEN','')).strip().upper()
    tabla_dest = str(row.get('TABLA_DESTINO','')).strip()
    campo_dest = str(row.get('CAMPO_DESTINO','')).strip()
    if tabla_orig and campo_orig and tabla_dest and campo_dest and tabla_orig!='NAN':
        orig_field_map[(tabla_orig, campo_orig)] = (tabla_dest, campo_dest)

# Read transformed SQL
with open('Reporte_SISNPPA.sql', 'r', encoding='utf-8') as f:
    sql = f.read()

report_lines = []
report_lines.append('Validation report for Reporte_SISNPPA.sql')
report_lines.append('='*60)

# 1) Find numeric IDE_PARAMETRODET or IDE_PARAMETRO occurrences
num_ids = set()
for m in re.finditer(r"\bIDE_PARAMETRODET\s*=\s*(\d+)", sql, flags=re.IGNORECASE):
    num_ids.add(m.group(1))
for m in re.finditer(r"\bIDE_PARAMETRO\s*=\s*(\d+)", sql, flags=re.IGNORECASE):
    num_ids.add(m.group(1))
for m in re.finditer(r"\bIDE_PARAMETRODET\s+IN\s*\(([^)]+)\)", sql, flags=re.IGNORECASE):
    nums = re.findall(r"\d+", m.group(1))
    num_ids.update(nums)
for m in re.finditer(r"\bIDE_PARAMETRO\s+IN\s*\(([^)]+)\)", sql, flags=re.IGNORECASE):
    nums = re.findall(r"\d+", m.group(1))
    num_ids.update(nums)

report_lines.append(f'Found numeric parameter IDs: {len(num_ids)}')
if num_ids:
    mapped = []
    unmapped = []
    for nid in sorted(num_ids, key=int):
        if nid in param_det_map:
            mapped.append((nid, 'IDE_PARAMETRODET', param_det_map[nid]))
        elif nid in param_map:
            mapped.append((nid, 'IDE_PARAMETRO', param_map[nid]))
        else:
            unmapped.append(nid)
    report_lines.append(f'  Mapped IDs: {len(mapped)}')
    for m in mapped:
        nid, typ, info = m
        report_lines.append(f'    {nid} ({typ}) -> dest table: {info[0]} field: {info[1]} (orig: {info[2]}.{info[3]})')
    report_lines.append(f'  Unmapped IDs: {len(unmapped)}')
    if unmapped:
        report_lines.append('    ' + ', '.join(unmapped))
else:
    report_lines.append('  No numeric parameter IDs found.')

# 2) Find JOINs to SPA_TG_PARAMETRO or SPA_TG_PARAMETRODET and capture ON clauses
joins = []
for m in re.finditer(r"(JOIN\s+(?:SISNPPA2\.)?SPA_TG_PARAMETRO(?:DET)?\b.*?\bON\b\s*(.*?))(?=\n\s*(?:JOIN|WHERE|GROUP|ORDER|UNION|$))",
                     sql, flags=re.IGNORECASE | re.DOTALL):
    join_full = m.group(1)
    on_clause = m.group(2).strip()
    joins.append((join_full.strip(), on_clause))

report_lines.append('\nJoins to SPA_TG_PARAMETRO* found: ' + str(len(joins)))
for i, (jf, on) in enumerate(joins,1):
    report_lines.append(f'  Join {i}:')
    # show first line of join and on clause
    first_line = jf.split('\n')[0]
    report_lines.append(f'    {first_line}')
    report_lines.append(f'    ON: {on}')
    # try to extract column comparisons
    comps = re.findall(r"(\w+\.\w+)\s*=\s*(\w+\.\w+|\d+)", on, flags=re.IGNORECASE)
    for c in comps:
        report_lines.append(f'      Comparison: {c[0]} = {c[1]}')
        # if one side is numeric, check mapping
        if re.match(r"^\d+$", c[1]):
            nid = c[1]
            if nid in param_det_map or nid in param_map:
                report_lines.append(f'        Numeric maps to ParametroFinal')
            else:
                report_lines.append(f'        Numeric NOT found in ParametroFinal')

# 3) Find occurrences of table.column and check against orig_field_map
report_lines.append('\nColumn occurrences matching origin fields:')
occ_matches = []
for m in re.finditer(r"\b(\w+)\.(\w+)\b", sql):
    tbl = m.group(1).strip()
    col = m.group(2).strip()
    key = (tbl.upper(), col.upper())
    if key in orig_field_map:
        occ_matches.append((tbl, col, orig_field_map[key]))

report_lines.append(f'  Found {len(occ_matches)} occurrences that match origin fields in ParametroFinal')
# list unique matches
seen = set()
for tbl, col, dest in occ_matches:
    k=(tbl.upper(),col.upper(),dest[0],dest[1])
    if k in seen: continue
    seen.add(k)
    report_lines.append(f'    {tbl}.{col} -> dest {dest[0]}.{dest[1]}')

# 4) Summarize recommendations
report_lines.append('\nRecommendations:')
if unmapped:
    report_lines.append('  - Some numeric parameter IDs found in SQL are not present in ParametroFinal.xlsx. Review and add mappings for these IDs:')
    report_lines.append('    ' + ', '.join(unmapped))
else:
    report_lines.append('  - All numeric parameter IDs found are present in ParametroFinal.xlsx (or mapped).')

if joins:
    report_lines.append('  - Review joins to SPA_TG_PARAMETRO* listed above and replace joins to SID param tables with joins to SISNPPA2.SPA_TG_PARAMETRO using the mapped destination columns when appropriate.')

report_lines.append('\nEnd of report')

with open('validacion_parametros.txt','w',encoding='utf-8') as f:
    f.write('\n'.join(report_lines))

print('Validation completed. See validacion_parametros.txt')
