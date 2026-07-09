import os
import re
import pandas as pd


def analizar_bloque_sql(contenido_sql, tabla_destino, campo_destino):
    """Analiza el bloque de inserción de una tabla destino específica en el SQL

    y extrae tanto las reglas dinámicas (parámetros) como las harcodeadas (CASE WHEN).
    """
    # 1. Intentar aislar el bloque INSERT INTO ... TABLA_DESTINO 
    # Busca desde INSERT hasta el fin del SELECT (usualmente marcado por FROM + la tabla origen o hasta DBMS_OUTPUT)
    patron_bloque = rf"(INSERT\s+INTO\s+(?:SISNPPA2\.)?{tabla_destino}\b.*?FROM\s+\S+\s+\b\w+.*?)(?=\n\s*DBMS_OUTPUT|^\s*COMMIT|^\s*EXCEPTION|/|$)"
    match_bloque = re.search(patron_bloque, contenido_sql, re.IGNORECASE | re.DOTALL | re.MULTILINE)
    
    bloque_codigo = match_bloque.group(1) if match_bloque else contenido_sql

    # --- CAPA A: EXTRAER LLAMADAS DINÁMICAS A LA TABLA PARAMETRO ---
    # Busca patrones como: stp.TABLA_ORIGEN = 'VALOR' o stp.CAMPO_ORIGEN = 'VALOR'
    patron_tabla_origen = r"TABLA_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"
    patron_campo_origen = r"CAMPO_ORIGEN\s*=\s*['\"]([^'\"]+)['\"]"
    
    tablas_origen_detectadas = re.findall(patron_tabla_origen, bloque_codigo, re.IGNORECASE)
    campos_origen_detectados = re.findall(patron_campo_origen, bloque_codigo, re.IGNORECASE)

    # Eliminar duplicados manteniendo el orden
    tablas_origen = sorted(list(set(tablas_origen_detectadas)))
    campos_origen = sorted(list(set(campos_origen_detectados)))

    # --- CAPA B: EXTRAER VALORES HARDCODEADOS (CASE WHEN / DIRECTOS) ---
    valores_hardcode = set()
    
    # Captura números después de un THEN en un bloque CASE (ej: THEN 10)
    patron_case = r'THEN\s+(\d+)\b'
    matches_case = re.findall(patron_case, bloque_codigo, re.IGNORECASE)
    for m in matches_case:
        valores_hardcode.add(int(m))

    # Captura asignaciones directas numéricas (ej: 5 AS IDE_ACTIVIDAD)
    patron_directo = rf'\b(\d+)\s+AS\s+{campo_destino}\b'
    matches_directo = re.findall(patron_directo, bloque_codigo, re.IGNORECASE)
    for m in matches_directo:
        valores_hardcode.add(int(m))

    return tablas_origen, campos_origen, sorted(list(valores_hardcode))


def generar_script_qa_dinamico_final(ruta_excel, ruta_sql, archivo_salida='validaciones_dinamicas_reales_qa.sql'):
    print("==========================================================")
    print("PARSER INGENIERO: EXTRACCION DINAMICA + HARDCODE DEL SQL")
    print("==========================================================\n")

    if not os.path.exists(ruta_excel) or not os.path.exists(ruta_sql):
        print("Error: Verifica la ruta de tus archivos de entrada.")
        return

    # 1. Leer el Excel únicamente para mapear el universo de Tablas y Columnas Destino
    df = pd.read_excel(ruta_excel)
    df.columns = df.columns.str.strip()
    df = df.dropna(subset=['TABLA_DESTINO', 'CAMPO_DESTINO'])

    # 2. Leer el script consolidado de migración
    with open(ruta_sql, 'r', encoding='utf-8') as f:
        contenido_sql = f.read()

    # 3. Agrupar por destino para consolidar la validación por campo
    grupos = df.groupby(['TABLA_DESTINO', 'CAMPO_DESTINO'])

    with open(archivo_salida, 'w', encoding='utf-8') as f:
        f.write("==============================================================================\n")
        f.write("-- SCRIPT DE AUDITORIA DINAMICA DE CALIDAD GLOBAL GENERADO AUTOMATICAMENTE\n")
        f.write("-- Analiza dinamicamente las llamadas a parametros y los CASE WHEN de tu ETL\n")
        f.write("==============================================================================\n\n")

        for (tabla_des, campo_des), _ in grupos:
            tabla_des = str(tabla_des).strip().upper()
            campo_des = str(campo_des).strip().upper()

            # Analizar el código SQL para esta columna destino
            tablas_origen, campos_origen, ids_hardcode = analizar_bloque_sql(contenido_sql, tabla_des, campo_des)

            condiciones_validas = []

            # 1. Construir la subconsulta dinámica si se detectaron mapeos a la tabla parametro en el SQL
            if tablas_origen and campos_origen:
                str_tablas = ", ".join([f"'{t}'" for t in tablas_origen])
                str_campos = ", ".join([f"'{c}'" for c in campos_origen])
                
                subconsulta_dinamica = f"""{campo_des} IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ({str_tablas}) 
                 AND stp.CAMPO_ORIGEN IN ({str_campos})
           )"""
                condiciones_validas.append(subconsulta_dinamica)

            # 2. Agregar la lista de excepciones en duro si se encontraron CASE WHEN irremediables
            if ids_hardcode:
                str_ids = ", ".join(map(str, ids_hardcode))
                condicion_hardcode = f"{campo_des} IN ({str_ids})"
                condiciones_validas.append(condicion_hardcode)

            # Unir ambas condiciones con un OR
            clausula_validacion_final = " OR \n           ".join(condiciones_validas)

            # Control por si un campo no tiene ninguna regla detectada (evitar errores de sintaxis)
            if not clausula_validacion_final:
                clausula_validacion_final = f"{campo_des} IS NOT NULL"

            # 3. Formatear la consulta final de auditoría exacta al formato solicitado
            query_sql = f"""-- AUDITORIA PARA: {tabla_des}.{campo_des}
SELECT '{tabla_des}' AS TABLA,
       '{campo_des}' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN {campo_des} IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT ({clausula_validacion_final}) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.{tabla_des};

"""
            f.write(query_sql)

    print(f"[OK] Se proceso todo tu universo de datos.")
    print(f"El script de validacion dinamica global se guardo en: '{archivo_salida}'")


if __name__ == "__main__":
    generar_script_qa_dinamico_final(
        ruta_excel="ParametroFinal.xlsx",
        ruta_sql="1_Scripts consolidado migracion SISPPA.sql"
    )