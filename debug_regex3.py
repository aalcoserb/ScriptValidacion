import re

# Leer el archivo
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
    print(f"Bloque encontrado. Longitud: {len(bloque_codigo)}")
    print("="*80)
    print("Primeros 1000 caracteres del bloque:")
    print(bloque_codigo[:1000])
    print("="*80)
    print("Buscando TABLA_ORIGEN directamente en el bloque:")
    if 'TABLA_ORIGEN' in bloque_codigo:
        print("  ENCONTRADO en el bloque")
        idx = bloque_codigo.find('TABLA_ORIGEN')
        print(f"  Posicion: {idx}")
        print(f"  Contexto: ...{bloque_codigo[max(0, idx-50):idx+100]}...")
    else:
        print("  NO encontrado")
        # Buscar variaciones
        if 'tabla_origen' in bloque_codigo.lower():
            print("  Encontrada variacion en minusculas")
else:
    print("No se encontro bloque INSERT")
