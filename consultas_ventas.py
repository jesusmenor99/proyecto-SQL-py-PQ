# consultas_ventas.py 
"""
Script de consultas para la base de datos de ventas.
Para usar ejecutar: python consultas_ventas.py

Todas las consultas usan nombres completos de tablas y columnas.
"""

import sqlite3
import pandas as pd
from tabulate import tabulate


BASE_DATOS = "ventas_limpia.db"


def conectar_bd():
    return sqlite3.connect(BASE_DATOS)

def ejecutar_consulta(conn, consulta, parametros=None):
    try:
        if parametros:
            df = pd.read_sql_query(consulta, conn, params=parametros)
        else:
            df = pd.read_sql_query(consulta, conn)
        return df
    except Exception as e:
        print(f"Error en la consulta: {e}")
        return None

def mostrar_resultados(df, titulo, max_filas=20):
    if df is None or df.empty:
        print("No se encontraron resultados.\n")
        return
    
    print(f"\n{'-'*40}")
    print(f"{titulo}")
    print(f"{'-'*40}")
    print(f"Total de registros: {len(df)}")
    print(f"\n{tabulate(df.head(max_filas), headers='keys', tablefmt='grid', showindex=False, floatfmt='.2f')}")
    
    if len(df) > max_filas:
        print(f"\n mostrando {max_filas} de {len(df)} registros")
    
    print(f"{'-'*60}\n")

def listar_tablas(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tablas = cursor.fetchall()
    print("\nTablas disponibles en la base de datos:")
    for tabla in tablas:
        print(f"   - {tabla[0]}")
    print()

def ver_estructura_tabla(conn, nombre_tabla):
    try:
        df = pd.read_sql_query(f"PRAGMA table_info({nombre_tabla})", conn)
        print(f"\nEstructura de la tabla '{nombre_tabla}':")
        print(tabulate(df[['name', 'type', 'notnull']], headers=['Columna', 'Tipo', 'No Nulo'], tablefmt='simple'))
    except Exception as e:
        print(f"Error: {e}")


#funciones para consultas
def consulta_ventas_por_cliente(conn):
    """Top 10 clientes por monto total de ventas"""
    consulta = """
    SELECT 
        Clientes.NombreCompleto,
        COUNT(Ventas.IdProducto) as NumeroCompras,
        SUM(Ventas.Venta) as TotalVendido,
        AVG(Ventas.Venta) as VentaPromedio
    FROM Ventas
    JOIN Clientes ON Ventas.IdCliente = Clientes.IdCliente
    GROUP BY Clientes.IdCliente, Clientes.NombreCompleto
    ORDER BY TotalVendido DESC
    LIMIT 10
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Top 10 Clientes por Monto de Ventas")

def consulta_ventas_por_mes(conn):
    """Ventas agrupadas por mes y año"""
    consulta = """
    SELECT 
        strftime('%Y-%m', Ventas."Fecha Orden") as Mes,
        COUNT(*) as Transacciones,
        SUM(Ventas.Venta) as TotalVenta,
        AVG(Ventas.Venta) as VentaPromedio
    FROM Ventas
    WHERE Ventas."Fecha Orden" IS NOT NULL
    GROUP BY Mes
    ORDER BY Mes DESC
    LIMIT 12
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Ventas por Mes (últimos 12 meses)")

def consulta_productos_mas_vendidos(conn):
    """Productos más vendidos por cantidad y por ingresos"""
    consulta = """
    SELECT 
        Productos.Producto,
        Productos.Color,
        SUM(Ventas.Cantidad) as UnidadesVendidas,
        SUM(Ventas.Venta) as IngresosTotales,
        AVG(Ventas.Precio) as PrecioPromedio
    FROM Ventas
    JOIN Productos ON Ventas.IdProducto = Productos.IdProducto
    GROUP BY Productos.IdProducto, Productos.Producto, Productos.Color
    ORDER BY UnidadesVendidas DESC
    LIMIT 10
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Top 10 Productos más Vendidos")

def consulta_ventas_por_ciudad(conn):
    """Ventas agrupadas por ciudad y país"""
    consulta = """
    SELECT 
        Geografia.País,
        Geografia.Ciudad,
        COUNT(*) as Transacciones,
        SUM(Ventas.Venta) as TotalVentas,
        AVG(Ventas.Venta) as TicketPromedio
    FROM Ventas
    JOIN Clientes ON Ventas.IdCliente = Clientes.IdCliente
    JOIN Geografia ON Clientes.CodGeografia = Geografia.IdGeografia
    GROUP BY Geografia.País, Geografia.Ciudad
    ORDER BY TotalVentas DESC
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Ventas por Ciudad")

def consulta_ventas_por_categoria(conn):
    """Ventas por categoría de producto"""
    consulta = """
    SELECT 
        Categorias.Categoría,
        COUNT(Ventas.IdProducto) as UnidadesVendidas,
        SUM(Ventas.Venta) as IngresosTotales,
        AVG(Ventas.Venta) as PrecioPromedio
    FROM Ventas
    JOIN Productos ON Ventas.IdProducto = Productos.IdProducto
    LEFT JOIN Subcategorias ON Productos.CodSubcategoria = Subcategorias.CodSubcategoria
    LEFT JOIN Categorias ON Subcategorias.IdCategoria = Categorias.IdCategoria
    GROUP BY Categorias.Categoría
    ORDER BY IngresosTotales DESC
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Ventas por Categoría de Producto")

def consulta_resumen_general(conn):
    """Resumen estadístico general de las ventas"""
    consulta = """
    SELECT 
        COUNT(*) as TotalTransacciones,
        SUM(Ventas.Venta) as FacturacionTotal,
        AVG(Ventas.Venta) as PromedioVentas,
        MIN(Ventas.Venta) as VentaMinima,
        MAX(Ventas.Venta) as VentaMaxima,
        COUNT(DISTINCT Ventas.IdCliente) as ClientesUnicos,
        COUNT(DISTINCT Ventas.IdProducto) as ProductosUnicos
    FROM Ventas
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Resumen General de Ventas")

def consulta_clientes_nuevos_por_mes(conn):
    """Clientes que hicieron su primera compra cada mes"""
    consulta = """
    WITH primera_compra AS (
        SELECT 
            Ventas.IdCliente,
            MIN(Ventas."Fecha Orden") as PrimeraFecha
        FROM Ventas
        WHERE Ventas."Fecha Orden" IS NOT NULL
        GROUP BY Ventas.IdCliente
    )
    SELECT 
        strftime('%Y-%m', primera_compra.PrimeraFecha) as Mes,
        COUNT(*) as NuevosClientes
    FROM primera_compra
    GROUP BY Mes
    ORDER BY Mes DESC
    LIMIT 12
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Nuevos Clientes por Mes")

def consulta_productos_sin_vender(conn):
    """Productos que nunca se han vendido"""
    consulta = """
    SELECT 
        Productos.IdProducto,
        Productos.Producto,
        Productos.Color,
        Productos.PrecioCatálogo
    FROM Productos
    LEFT JOIN Ventas ON Productos.IdProducto = Ventas.IdProducto
    WHERE Ventas.IdProducto IS NULL
    ORDER BY Productos.Producto
    """
    df = ejecutar_consulta(conn, consulta)
    mostrar_resultados(df, "Productos sin ventas registradas")

def consulta_personalizada(conn):
    """Permite al usuario escribir su propia consulta SQL"""
    print("\n" + "-"*40)
    print("CONSULTA PERSONALIZADA")
    print("-"*40)
    print("Escribe tu consulta SQL:")
    print("Ejemplo: SELECT * FROM Ventas LIMIT 5")
    print("Ejemplo: SELECT NombreCompleto FROM Clientes WHERE Ingresos > 50000")
    print("Para salir, escribe 'salir'")
    
    lineas = []
    while True:
        linea = input("SQL> ")
        if linea.lower() == 'salir':
            return
        lineas.append(linea)
        if linea.strip().endswith(';') or linea == '':
            break
    
    consulta = '\n'.join(lineas).rstrip(';')
    
    if not consulta.strip():
        print("Consulta vacía\n")
        return
    
    df = ejecutar_consulta(conn, consulta)
    if df is not None:
        mostrar_resultados(df, "Resultado de consulta personalizada")

#menu principal con opciones
def mostrar_menu():
    print("\n" + "-"*40)
    print("SISTEMA DE CONSULTAS - BASE DE DATOS DE VENTAS")
    print("-"*40)
    print("""
┌────┬────────────────────────────────────────────────────────────┐
│ #  │ Consulta                                                   │
├────┼────────────────────────────────────────────────────────────┤
│ 1  │ Resumen general de ventas                                  │
│ 2  │ Top 10 clientes por monto de ventas                        │
│ 3  │ Ventas mensuales (últimos 12 meses)                        │
│ 4  │ Top 10 productos más vendidos                              │
│ 5  │ Ventas por ciudad y país                                   │
│ 6  │ Ventas por categoría de producto                           │
│ 7  │ Nuevos clientes por mes                                    │
│ 8  │ Productos que nunca se han vendido                         │
├────┼────────────────────────────────────────────────────────────┤
│ 9  │ Ver listado de tablas disponibles                          │
│ 10 │ Ver estructura de una tabla                                │
│ 11 │ Consulta personalizada (escribir SQL libre)                │
├────┼────────────────────────────────────────────────────────────┤
│ 0  │ Salir                                                      │
└────┴────────────────────────────────────────────────────────────┘
""")

def main():
    conn = conectar_bd()
    
    print("\nConexión exitosa a la base de datos")
    print(f"Archivo: {BASE_DATOS}")
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\n Selecciona una opción (0-11): ").strip()
            
            if opcion == '0':
                print("\n Hasta luego. Base de datos cerrada.")
                break
            elif opcion == '1':
                consulta_resumen_general(conn)
            elif opcion == '2':
                consulta_ventas_por_cliente(conn)
            elif opcion == '3':
                consulta_ventas_por_mes(conn)
            elif opcion == '4':
                consulta_productos_mas_vendidos(conn)
            elif opcion == '5':
                consulta_ventas_por_ciudad(conn)
            elif opcion == '6':
                consulta_ventas_por_categoria(conn)
            elif opcion == '7':
                consulta_clientes_nuevos_por_mes(conn)
            elif opcion == '8':
                consulta_productos_sin_vender(conn)
            elif opcion == '9':
                listar_tablas(conn)
            elif opcion == '10':
                print("\n Tablas disponibles:")
                listar_tablas(conn)
                tabla = input("Nombre de la tabla a inspeccionar: ").strip()
                ver_estructura_tabla(conn, tabla)
            elif opcion == '11':
                consulta_personalizada(conn)
            else:
                print("Opción no válida. Intenta de nuevo.")
            
            input("\n Presiona Enter para continuar...")
            
        except KeyboardInterrupt:
            print("\n\n Sesión interrumpida. Cerrando conexión...")
            break
        except Exception as e:
            print(f"\n Error inesperado: {e}")
            input("\n Presiona Enter para continuar...")
    
    conn.close()

if __name__ == "__main__":
    main()