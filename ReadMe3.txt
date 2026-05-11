# CONEXIÓN SQLITE A EXCEL - GUÍA RÁPIDA

## Requisitos
- Excel (2016 o superior)
- Archivo .db ya creado en SQLite

## INSTALACIÓN 

### 1. Identificar tu Excel
ve a archivo, después "cuenta" y "acerca de excel"
revisa si dice 32bits o 64bits

### 2. Instalar driver ODBC
- Si Excel es 64 bits: descarga sqliteodbc_w64.exe
- Si Excel es 32 bits: descarga sqliteodbc.exe
Descarga desde: http://www.ch-werner.de/sqliteodbc/

Ejecuta e instala 

### 3. Crear el DSN 
Presiona simultáneamente las teclas Windows + R, después escribe "odbcad32.exe" y ejecuta

en la siguiente ventana ve a las opciones superiores y selecciona System DSN 

1. PRESIONA "Agregar" o "ADD"
2. SELECCIONA LA OPCIÓN QUE DICE "SQLite3 ODBC Driver"
3. Presiona "terminar" o "finish"
4. En "Data Source Name"  o nombre escribir el nombre que quieras para identificar el dsn
5. En "Database"  o "nombre de base de dato" click en "buscar o "browser" y seleccionar tu archivo .db
6. ACTIVAR la opción "OEMCP Translation" (importante)
7. Presionar "OK"


## CONECTAR EN EXCEL 

1. Excel → pestaña Datos → Obtener datos → Desde otros orígenes → Desde ODBC
2. Seleccionar tu DSN (el nombre colocado anteriormente)
3. Click Aceptar
4. Elegir las tablas que quieras importar
5. Click Cargar o Transformar datos

## ACTUALIZAR DATOS

- Para actualizar: Datos → Actualizar todo (Ctrl + Alt + F5)

## PARA USAR OTRA BASE DE DATOS

Tienes 3 opciones:

OPCIÓN 1: Crear otro DSN 
- Repite el paso 3 con otro nombre 

OPCIÓN 2: Modificar el DSN existente
- Administrador ODBC → Configurar → Cambiar la ruta del Database

OPCIÓN 3: Usar cadena de conexión directa
- En Excel: Desde ODBC → Usar cadena de conexión
- Escribir: DRIVER={SQLite3 ODBC Driver};Database=C:\ruta\tu_base.db;OEMCPTranslation=1;

## ERRORES COMUNES

"Driver no encontrado" → Instalaste la arquitectura incorrecta (32/64 bits)

"out of memory" o "SQLSetConnectAttr failed" → Usa "SQLite3 ODBC Driver" y activa "OEMCP Translation"

## NOTAS
- El driver se instala UNA SOLA VEZ
- El DSN se crea UNA SOLA VEZ por base de datos
- No necesitas reinstalar nada para usar otra base