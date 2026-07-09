import re

# Leer el archivo
try:
    with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='utf-8') as f:
        contenido_sql = f.read()
except UnicodeDecodeError:
    with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='latin-1') as f:
        contenido_sql = f.read()

# Aislar el bloque INSERT CON EL NUEVO PATRON
tabla_destino = "SPA_TMD_SERVICIO_RECIBIDO"
patron_bloque_nuevo = rf"(INSERT\s+INTO\s+(?:SISNPPA2\.)?{tabla_destino}\b.*?FROM\s+\S+\s+\b\w+.*?)(?=\n\s*DBMS_OUTPUT|^\s*COMMIT|^\s*EXCEPTION|/|$)"
match_bloque = re.search(patron_bloque_nuevo, contenido_sql, re.IGNORECASE | re.DOTALL | re.MULTILINE)

if match_bloque:
    bloque_codigo = match_bloque.group(1)
    print(f"Bloque encontrado. Longitud: {len(bloque_codigo)}")
    print("="*80)
    if len(bloque_codigo) > 500:
        print("Ultimos 500 caracteres del bloque:")
        print(bloque_codigo[-500:])
    else:
        print("Contenido completo:")
        print(bloque_codigo)
    print("="*80)
    print("Buscando TABLA_ORIGEN en el bloque:")
    if 'TABLA_ORIGEN' in bloque_codigo:
        print("  ENCONTRADO")
        idx = bloque_codigo.find('TABLA_ORIGEN')
        print(f"  Posicion: {idx}")
        print(f"  Contexto: ...{bloque_codigo[max(0, idx-100):idx+150]}...")
        
        # Ahora probar el regex
        patron_tabla_origen = r"TABLA_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"
        matches = re.findall(patron_tabla_origen, bloque_codigo, re.IGNORECASE)
        print(f"\n  Regex matches para TABLA_ORIGEN: {matches}")
        
        patron_campo_origen = r"CAMPO_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"
        matches = re.findall(patron_campo_origen, bloque_codigo, re.IGNORECASE)
        print(f"  Regex matches para CAMPO_ORIGEN: {matches}")
    else:
        print("  NO encontrado")
else:
    print("No se encontro bloque INSERT")
