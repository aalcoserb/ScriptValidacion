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
    
    # Buscar la línea que contiene TABLA_ORIGEN
    lineas = bloque_codigo.split('\n')
    for i, linea in enumerate(lineas):
        if 'TABLA_ORIGEN' in linea:
            print(f"Linea {i}: {repr(linea)}")
            
            # Probar regex en esta linea específica
            patron = r"TABLA_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"
            matches = re.findall(patron, linea, re.IGNORECASE)
            print(f"Matches en esta linea: {matches}\n")
            
            # Mostrar cada carácter alrededor de TABLA_ORIGEN
            print("Caracteres hexadecimales alrededor de TABLA_ORIGEN:")
            idx = linea.find('TABLA_ORIGEN')
            if idx >= 0:
                for j in range(max(0, idx-5), min(len(linea), idx+50)):
                    c = linea[j]
                    print(f"  {j}: '{c}' (ord={ord(c)}, hex={hex(ord(c))})")
