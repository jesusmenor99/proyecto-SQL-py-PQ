README de: etl_ventas_totales.py
# ETL - Ventas Totales

## ¿Qué hace este script?

Toma el archivo Excel "Ventas_totales.xlsx" y:
- Limpia la tabla de Clientes (une nombres en una sola columna)
- Normaliza las fechas en la tabla Ventas
- Guarda TODAS las hojas en una base de datos SQLite (ventas_limpia.db)

## Requisitos

Instalar pandas
comando: "pip install pandas openpyxl"

## Cómo usarlo

1. Coloca el script en la misma carpeta que "Ventas_totales.xlsx"
2. Ejecuta: python etl_ventas_totales.py

## Qué se obtiene

- Archivo "ventas_limpia.db" 
- Las siguientes tablas: Ventas, Clientes, Geografia, Productos, Subcategorias, Categorías

## Notas

- Los datos vacíos se conservan como están
- El script NO modifica el archivo Excel original
- Para actualizar la base, solo vuelve a ejecutar el script