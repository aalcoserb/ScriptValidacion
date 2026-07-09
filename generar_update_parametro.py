import pandas as pd
from datetime import datetime

print("="*80)
print("GENERANDO SCRIPT UPDATE PARA SPA_TG_PARAMETRO")
print("="*80)

# 1. Leer ParametroFinal.xlsx
print("\n1. Leyendo ParametroFinal.xlsx...")
df = pd.read_excel('ParametroFinal.xlsx')
df.columns = df.columns.str.strip()

print(f"   Total de registros: {len(df)}")
print(f"   Columnas: {list(df.columns)}")

# 2. Filtrar registros con TABLA_DESTINO y CAMPO_DESTINO completados
df_completos = df.dropna(subset=['TABLA_DESTINO', 'CAMPO_DESTINO'])
print(f"\n2. Registros con TABLA_DESTINO y CAMPO_DESTINO: {len(df_completos)}")

if len(df_completos) == 0:
    print("   No hay registros con destino para actualizar.")
else:
    # 3. Generar script UPDATE
    fecha_modificacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open('update_SPA_TG_PARAMETRO.sql', 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("-- SCRIPT UPDATE PARA TABLA SPA_TG_PARAMETRO\n")
        f.write("-- Actualiza TABLA_DESTINO y CAMPO_DESTINO basado en ParametroFinal.xlsx\n")
        f.write("-- Fecha generacion: " + fecha_modificacion + "\n")
        f.write("="*80 + "\n\n")
        
        f.write("BEGIN\n\n")
        
        contador = 0
        for idx, row in df_completos.iterrows():
            ide_parametro = row.get('IDE_PARAMETRO')
            tabla_destino = str(row.get('TABLA_DESTINO')).strip().upper()
            campo_destino = str(row.get('CAMPO_DESTINO')).strip().upper()
            
            # Solo generar UPDATE si hay IDE_PARAMETRO válido
            if pd.notna(ide_parametro) and ide_parametro != 'NaN':
                try:
                    ide_param_int = int(ide_parametro)
                    
                    update_stmt = f"""    UPDATE SISNPPA2.SPA_TG_PARAMETRO
    SET TABLA_DESTINO = '{tabla_destino}',
        CAMPO_DESTINO = '{campo_destino}',
        IDE_USUARIOMODIFICACION = 2,
        FEC_MODIFICACION = TIMESTAMP '{fecha_modificacion}.000000'
    WHERE IDE_PARAMETRO = {ide_param_int};
"""
                    f.write(update_stmt + "\n")
                    contador += 1
                except:
                    print(f"   Advertencia: No se pudo procesar IDE_PARAMETRO={ide_parametro}")
        
        f.write("    COMMIT;\n\n")
        f.write("EXCEPTION\n")
        f.write("    WHEN OTHERS THEN\n")
        f.write("        DBMS_OUTPUT.PUT_LINE('Error durante actualizacion: ' || SQLERRM);\n")
        f.write("        ROLLBACK;\n")
        f.write("END;\n")
        f.write("/\n")
    
    print(f"\n3. Script UPDATE generado con {contador} sentencias UPDATE")
    print(f"   Archivo guardado: 'update_SPA_TG_PARAMETRO.sql'")
    
    # 4. Mostrar resumen
    print("\n" + "="*80)
    print("RESUMEN DE ACTUALIZACIONES")
    print("="*80)
    print(f"Total de registros a actualizar: {contador}")
    
    # Mostrar primeros 5
    print("\nPrimeras 5 actualizaciones:")
    for i, (idx, row) in enumerate(df_completos.head(5).iterrows()):
        ide_parametro = int(row.get('IDE_PARAMETRO'))
        tabla_destino = str(row.get('TABLA_DESTINO')).strip().upper()
        campo_destino = str(row.get('CAMPO_DESTINO')).strip().upper()
        print(f"  {i+1}. IDE_PARAMETRO={ide_parametro} -> {tabla_destino}.{campo_destino}")
    
    if len(df_completos) > 5:
        print(f"  ... y {len(df_completos) - 5} mas")
    
    print("\n" + "="*80)
    print("UPDATE DE PARAMETROS COMPLETADO")
    print("="*80)
