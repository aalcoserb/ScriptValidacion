import pandas as pd
from datetime import datetime

print("="*80)
print("GENERANDO SCRIPT UPDATE MEJORADO PARA SPA_TG_PARAMETRO")
print("="*80)

# 1. Leer ParametroFinal.xlsx
print("\n1. Leyendo ParametroFinal.xlsx...")
df = pd.read_excel('ParametroFinal.xlsx')
df.columns = df.columns.str.strip()

print(f"   Total de registros: {len(df)}")

# 2. Filtrar registros con TABLA_DESTINO y CAMPO_DESTINO completados
df_completos = df.dropna(subset=['TABLA_DESTINO', 'CAMPO_DESTINO'])
print(f"\n2. Registros con TABLA_DESTINO y CAMPO_DESTINO: {len(df_completos)}")

# 3. Identificar registros para SPA_TMM_PRODUCTOR_DOCUMENTO
df_producto_doc = df_completos[df_completos['TABLA_DESTINO'].str.upper() == 'SPA_TMM_PRODUCTOR_DOCUMENTO']
print(f"\n3. Registros para SPA_TMM_PRODUCTOR_DOCUMENTO: {len(df_producto_doc)}")

if len(df_completos) == 0:
    print("   No hay registros con destino para actualizar.")
else:
    # 4. Generar script UPDATE mejorado
    fecha_modificacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open('update_SPA_TG_PARAMETRO.sql', 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("-- SCRIPT UPDATE PARA TABLA SPA_TG_PARAMETRO\n")
        f.write("-- Actualiza TABLA_DESTINO, CAMPO_DESTINO, IDE_PARAMETRODET, CAMPO_ORIGEN, TABLA_ORIGEN\n")
        f.write("-- Basado en ParametroFinal.xlsx\n")
        f.write("-- Fecha generacion: " + fecha_modificacion + "\n")
        f.write("="*80 + "\n\n")
        
        f.write("BEGIN\n\n")
        
        contador = 0
        contador_mejorado = 0
        
        for idx, row in df_completos.iterrows():
            ide_parametro = row.get('IDE_PARAMETRO')
            tabla_destino = str(row.get('TABLA_DESTINO')).strip().upper()
            campo_destino = str(row.get('CAMPO_DESTINO')).strip().upper()
            
            # Solo generar UPDATE si hay IDE_PARAMETRO válido
            if pd.notna(ide_parametro) and ide_parametro != 'NaN':
                try:
                    ide_param_int = int(ide_parametro)
                    
                    # Verificar si es SPA_TMM_PRODUCTOR_DOCUMENTO para incluir campos adicionales
                    if tabla_destino == 'SPA_TMM_PRODUCTOR_DOCUMENTO':
                        ide_parametrodet = row.get('IDE_PARAMETRODET')
                        campo_origen = row.get('CAMPO_ORIGEN')
                        tabla_origen = row.get('TABLA_ORIGEN')
                        
                        # Manejar valores nulos
                        ide_parametrodet_val = f"{int(ide_parametrodet)}" if pd.notna(ide_parametrodet) else "NULL"
                        campo_origen_val = f"'{str(campo_origen).strip()}'" if pd.notna(campo_origen) else "NULL"
                        tabla_origen_val = f"'{str(tabla_origen).strip()}'" if pd.notna(tabla_origen) else "NULL"
                        
                        update_stmt = f"""    UPDATE SISNPPA2.SPA_TG_PARAMETRO
    SET TABLA_DESTINO = '{tabla_destino}',
        CAMPO_DESTINO = '{campo_destino}',
        IDE_PARAMETRODET = {ide_parametrodet_val},
        CAMPO_ORIGEN = {campo_origen_val},
        TABLA_ORIGEN = {tabla_origen_val},
        IDE_USUARIOMODIFICACION = 2,
        FEC_MODIFICACION = TIMESTAMP '{fecha_modificacion}.000000'
    WHERE IDE_PARAMETRO = {ide_param_int};
"""
                        contador_mejorado += 1
                    else:
                        update_stmt = f"""    UPDATE SISNPPA2.SPA_TG_PARAMETRO
    SET TABLA_DESTINO = '{tabla_destino}',
        CAMPO_DESTINO = '{campo_destino}',
        IDE_USUARIOMODIFICACION = 2,
        FEC_MODIFICACION = TIMESTAMP '{fecha_modificacion}.000000'
    WHERE IDE_PARAMETRO = {ide_param_int};
"""
                    
                    f.write(update_stmt + "\n")
                    contador += 1
                except Exception as e:
                    print(f"   Advertencia: No se pudo procesar IDE_PARAMETRO={ide_parametro}, Error: {str(e)}")
        
        f.write("    COMMIT;\n\n")
        f.write("EXCEPTION\n")
        f.write("    WHEN OTHERS THEN\n")
        f.write("        DBMS_OUTPUT.PUT_LINE('Error durante actualizacion: ' || SQLERRM);\n")
        f.write("        ROLLBACK;\n")
        f.write("END;\n")
        f.write("/\n")
    
    print(f"\n4. Script UPDATE generado:")
    print(f"   Total de sentencias UPDATE: {contador}")
    print(f"   - Mejoradas (SPA_TMM_PRODUCTOR_DOCUMENTO): {contador_mejorado}")
    print(f"   - Estándar (otras tablas): {contador - contador_mejorado}")
    print(f"   Archivo guardado: 'update_SPA_TG_PARAMETRO.sql'")
    
    # 5. Mostrar resumen
    print("\n" + "="*80)
    print("RESUMEN DE ACTUALIZACIONES MEJORADAS")
    print("="*80)
    print(f"Total de registros a actualizar: {contador}")
    print(f"Registros con campos completos (PRODUCTOR_DOCUMENTO): {contador_mejorado}")
    
    # Mostrar primeras 3 actualizaciones mejoradas
    print("\nPrimeras 3 actualizaciones mejoradas (SPA_TMM_PRODUCTOR_DOCUMENTO):")
    for i, (idx, row) in enumerate(df_producto_doc.head(3).iterrows()):
        ide_parametro = int(row.get('IDE_PARAMETRO'))
        tabla_destino = str(row.get('TABLA_DESTINO')).strip().upper()
        campo_destino = str(row.get('CAMPO_DESTINO')).strip().upper()
        ide_parametrodet = row.get('IDE_PARAMETRODET')
        campo_origen = row.get('CAMPO_ORIGEN')
        tabla_origen = row.get('TABLA_ORIGEN')
        print(f"  {i+1}. IDE_PARAMETRO={ide_parametro}")
        print(f"     TABLA_DESTINO.CAMPO_DESTINO: {tabla_destino}.{campo_destino}")
        print(f"     IDE_PARAMETRODET={ide_parametrodet}, CAMPO_ORIGEN={campo_origen}, TABLA_ORIGEN={tabla_origen}")
    
    if len(df_producto_doc) > 3:
        print(f"  ... y {len(df_producto_doc) - 3} mas")
    
    print("\n" + "="*80)
    print("UPDATE DE PARAMETROS MEJORADO COMPLETADO")
    print("="*80)
