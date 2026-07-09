import re

sql_sample = "(SELECT stp.IDE_PARAMETRO FROM SISNPPA2.SPA_TG_PARAMETRO stp WHERE IDE_PARAMETRODET = b.IDE_CODBIENSERV AND stp.TABLA_ORIGEN ='SID_TMM_BIENSERV' AND stp.CAMPO_ORIGEN='IDE_CODBIENSERV') AS IDE_CODBIENSERV,"

patron_tabla_origen = r"TABLA_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"
patron_campo_origen = r"CAMPO_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"

print("SQL Sample:")
print(sql_sample)
print("\n" + "="*80)

tablas_origen = re.findall(patron_tabla_origen, sql_sample, re.IGNORECASE)
campos_origen = re.findall(patron_campo_origen, sql_sample, re.IGNORECASE)

print("Resultado busqueda TABLA_ORIGEN:")
print(f"  Patron: {patron_tabla_origen}")
print(f"  Encontrados: {tablas_origen}")

print("\nResultado busqueda CAMPO_ORIGEN:")
print(f"  Patron: {patron_campo_origen}")
print(f"  Encontrados: {campos_origen}")

# Probar con el archivo real
print("\n" + "="*80)
print("Probando con archivo SQL real:")

try:
    with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='utf-8') as f:
        contenido_sql = f.read()
except UnicodeDecodeError:
    with open('1_Scripts consolidado migracion SISPPA.sql', 'r', encoding='latin-1') as f:
        contenido_sql = f.read()

# Aislar el bloque INSERT
tabla_destino = "SPA_TMD_SERVICIO_RECIBIDO"
patron_bloque = rf"(INSERT\s+INTO\s+(?:SISNPPA2\.)?{tabla_destino}\b.*?)(?=INSERT\s+INTO|DBMS_OUTPUT|\bEND\b|;|$)"
match_bloque = re.search(patron_bloque, contenido_sql, re.IGNORECASE | re.DOTALL)

if match_bloque:
    bloque_codigo = match_bloque.group(1)
    print(f"Bloque encontrado. Longitud: {len(bloque_codigo)} caracteres")
    
    # Buscar patrones
    tablas_origen = re.findall(patron_tabla_origen, bloque_codigo, re.IGNORECASE)
    campos_origen = re.findall(patron_campo_origen, bloque_codigo, re.IGNORECASE)
    
    print(f"\nTABLA_ORIGEN encontrados: {tablas_origen}")
    print(f"CAMPO_ORIGEN encontrados: {campos_origen}")
    
    # Mostrar la parte relevante del bloque donde deberia estar
    print("\n" + "="*80)
    print("Buscando patrones de parametro en el bloque:")
    matches_tabla = re.finditer(r"TABLA_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]", bloque_codigo, re.IGNORECASE)
    for m in matches_tabla:
        print(f"  Encontrado TABLA_ORIGEN: '{m.group(1)}' en posicion {m.start()}")
        print(f"    Contexto: ...{bloque_codigo[max(0, m.start()-50):m.end()+50]}...")
else:
    print("No se encontro bloque INSERT para esta tabla")
