==============================================================================
-- SCRIPT DE AUDITORIA DINAMICA DE CALIDAD GLOBAL GENERADO AUTOMATICAMENTE
-- Analiza dinamicamente las llamadas a parametros y los CASE WHEN de tu ETL
==============================================================================

-- AUDITORIA PARA: SPA_TG_ORGANIZACION.IDE_TIPOORGANIZACION
SELECT 'SPA_TG_ORGANIZACION' AS TABLA,
       'IDE_TIPOORGANIZACION' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_TIPOORGANIZACION IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_TIPOORGANIZACION IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TG_ORGANIZACION') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_ORG')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TG_ORGANIZACION;

-- AUDITORIA PARA: SPA_TG_PRODUCTO.IDE_TIPOCLASE
SELECT 'SPA_TG_PRODUCTO' AS TABLA,
       'IDE_TIPOCLASE' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_TIPOCLASE IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_TIPOCLASE IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TG_PRODUCTO') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_CLASEPROD')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TG_PRODUCTO;

-- AUDITORIA PARA: SPA_TMD_EXTENSION_RECIBIDO.IDE_SERVICIOEXTENSION
SELECT 'SPA_TMD_EXTENSION_RECIBIDO' AS TABLA,
       'IDE_SERVICIOEXTENSION' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_SERVICIOEXTENSION IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_SERVICIOEXTENSION IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_SERVEXTENSION') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_SERVEXTENTIPO')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMD_EXTENSION_RECIBIDO;

-- AUDITORIA PARA: SPA_TMD_SERVICIO_RECIBIDO.IDE_SERVICIO
SELECT 'SPA_TMD_SERVICIO_RECIBIDO' AS TABLA,
       'IDE_SERVICIO' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_SERVICIO IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_SERVICIO IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_BIENSERV') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_CODBIENSERV')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMD_SERVICIO_RECIBIDO;

-- AUDITORIA PARA: SPA_TMM_FASE_PRODUCCION.IDE_FASEPRODUCCION
SELECT 'SPA_TMM_FASE_PRODUCCION' AS TABLA,
       'IDE_FASEPRODUCCION' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_FASEPRODUCCION IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_FASEPRODUCCION IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_CADVALOR') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_CODCADVALOR')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_FASE_PRODUCCION;

-- AUDITORIA PARA: SPA_TMM_PARCELA_CUESTIONARIO.IDE_REGIMENPROPIEDAD
SELECT 'SPA_TMM_PARCELA_CUESTIONARIO' AS TABLA,
       'IDE_REGIMENPROPIEDAD' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_REGIMENPROPIEDAD IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_REGIMENPROPIEDAD IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMD_ACTIV_PARCELA') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_REGPROPIEDAD')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PARCELA_CUESTIONARIO;

-- AUDITORIA PARA: SPA_TMM_PARCELA_REGIMEN.IDE_REGIMENTENENCIA
SELECT 'SPA_TMM_PARCELA_REGIMEN' AS TABLA,
       'IDE_REGIMENTENENCIA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_REGIMENTENENCIA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_REGIMENTENENCIA IS NOT NULL) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PARCELA_REGIMEN;

-- AUDITORIA PARA: SPA_TMM_PRODUCCION_VENTA.IDE_GRUPOVENTA
SELECT 'SPA_TMM_PRODUCCION_VENTA' AS TABLA,
       'IDE_GRUPOVENTA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_GRUPOVENTA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_GRUPOVENTA IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_VTAPRODUCCION') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_PRODVTA')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCCION_VENTA;

-- AUDITORIA PARA: SPA_TMM_PRODUCTOR_ACTIVIDAD.IDE_ACTIVIDADREMUNERADA
SELECT 'SPA_TMM_PRODUCTOR_ACTIVIDAD' AS TABLA,
       'IDE_ACTIVIDADREMUNERADA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_ACTIVIDADREMUNERADA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_ACTIVIDADREMUNERADA IS NOT NULL) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCTOR_ACTIVIDAD;

-- AUDITORIA PARA: SPA_TMM_PRODUCTOR_CUESTIONARIO.IDE_LENGUA
SELECT 'SPA_TMM_PRODUCTOR_CUESTIONARIO' AS TABLA,
       'IDE_LENGUA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_LENGUA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_LENGUA IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TG_PERSONA') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_IDIOMA')
           ) OR 
           IDE_LENGUA IN (0, 8, 10, 11, 15, 16, 17, 18, 141, 256, 257, 361)) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCTOR_CUESTIONARIO;

-- AUDITORIA PARA: SPA_TMM_PRODUCTOR_DOCUMENTO.IDE_TIPOTENENCIA
SELECT 'SPA_TMM_PRODUCTOR_DOCUMENTO' AS TABLA,
       'IDE_TIPOTENENCIA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_TIPOTENENCIA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_TIPOTENENCIA IS NOT NULL) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCTOR_DOCUMENTO;

-- AUDITORIA PARA: SPA_TMM_PRODUCTOR_ENT.IDE_ENTIDADFINANCIERA
SELECT 'SPA_TMM_PRODUCTOR_ENT' AS TABLA,
       'IDE_ENTIDADFINANCIERA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_ENTIDADFINANCIERA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_ENTIDADFINANCIERA IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_FINANZUTIL') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_FINANUTILIZADOTIPO')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCTOR_ENT;

-- AUDITORIA PARA: SPA_TMM_PRODUCTOR_ENT_CTA.IDE_ENTIDADCUENTA
SELECT 'SPA_TMM_PRODUCTOR_ENT_CTA' AS TABLA,
       'IDE_ENTIDADCUENTA' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_ENTIDADCUENTA IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_ENTIDADCUENTA IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_CTAAHORRO') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_CTAAHORROTIPO')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCTOR_ENT_CTA;

-- AUDITORIA PARA: SPA_TMM_PRODUCTOR_FINANC.IDE_FINANCIAMIENTO
SELECT 'SPA_TMM_PRODUCTOR_FINANC' AS TABLA,
       'IDE_FINANCIAMIENTO' AS COLUMNA,
       COUNT(*) AS TOTAL_REGISTROS,
       
       -- 1. TOTAL NULOS: Registros que migraron pero no se les encontró equivalencia
       COUNT(CASE WHEN IDE_FINANCIAMIENTO IS NULL THEN 1 END) AS TOTAL_NULOS,
       
       -- 2. TOTAL FUERA DE RANGO: 
       -- Evalúa dinámicamente según parámetros extraídos y/o valores fijos del script
       COUNT(CASE 
           WHEN NOT (IDE_FINANCIAMIENTO IN (
               SELECT stp.IDE_PARAMETRO 
               FROM SISNPPA2.SPA_TG_PARAMETRO stp 
               WHERE stp.TABLA_ORIGEN IN ('SID_TMM_ENTFINANZ') 
                 AND stp.CAMPO_ORIGEN IN ('IDE_ENTFINANTIPO')
           )) THEN 1 
       END) AS TOTAL_FUERA_DE_RANGO
FROM SISNPPA2.SPA_TMM_PRODUCTOR_FINANC;

