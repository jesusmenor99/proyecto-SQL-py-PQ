README de: consultas_ventas.py

# Sistema de Consultas - Base de Datos de Ventas

## Requisitos
- Python 3.6 o superior
- Archivo `ventas_limpia.db` en la misma carpeta

## Instalación
1. Instalar dependencias:
   pip install pandas tabulate

## Uso
1. Ejecutar: python consultas_ventas.py
2. Seleccionar una opción del menú (1-11)
3. Para salir: opción 0

## Consultas personalizadas (opción 11)
Puedes escribir tus propias consultas SQL. Ejemplos:

- Ver todas las ventas: SELECT * FROM Ventas LIMIT 10
- Clientes con ingresos > 50000: SELECT * FROM Clientes WHERE Ingresos > 50000
- Productos de color rojo: SELECT * FROM Productos WHERE Color = 'Rojo'

## Nota
Las consultas no modifican la base de datos, solo leen información.