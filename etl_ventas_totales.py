# etl_ventas_totales.py
import pandas as pd
import sqlite3
import re


ARCHIVO_EXCEL = "Ventas_totales.xlsx"
BASE_DATOS_SQLITE = "ventas_limpia.db"

#funciones para limpiar cada hoja del archivo
def limpiar_clientes(df):
    
    # Rellenar Nombres2 vacios con string vacio
    df['Nombres2'] = df['Nombres2'].fillna('')
    
    # unir columnas con nombres y apellidos
    df['NombreCompleto'] = (df['Nombre'] + ' ' + df['Nombres2'] + ' ' + df['Apellido'])
    df['NombreCompleto'] = df['NombreCompleto'].str.replace(r'\s+', ' ', regex=True).str.strip()
    
    # eliminar las columnas que se unieron
    df = df.drop(columns=['Nombre', 'Nombres2', 'Apellido'])
    
    # normalizamos fecha por si acaso algun formato esta mal
    df['Nacimiento'] = pd.to_datetime(df['Nacimiento'], errors='coerce')
    
    return df

def limpiar_ventas(df):
    #arreglarmos fecha por si acaso algun formato esta mal
    df['Fecha Orden'] = pd.to_datetime(df['Fecha Orden'], errors='coerce')

    return df

def limpiar_productos(df):
    
    # Convertir PrecioCatálogo a numero
    df['PrecioCatálogo'] = pd.to_numeric(df['PrecioCatálogo'], errors='coerce')
    
    return df


#proceso principal

def main():
 
    # Leer Excel
    excel_file = pd.ExcelFile(ARCHIVO_EXCEL)
    
    # Conectar a SQLite
    conn = sqlite3.connect(BASE_DATOS_SQLITE)
    
    # Procesar cada hoja y limpiar
    for hoja in excel_file.sheet_names:
        df = pd.read_excel(excel_file, sheet_name=hoja)
        
        if hoja == 'Clientes':
            df = limpiar_clientes(df)
        elif hoja == 'Ventas':
            df = limpiar_ventas(df)
        elif hoja == 'Productos':
            df = limpiar_productos(df)
        else:
            print("Hoja sin necesidad de limpiar")
        
        # Guardar en SQLite
        df.to_sql(hoja, conn, if_exists='replace', index=False)
        print(f"Guardado en tabla '{hoja}'")
    
    conn.close()
    
    print(f"ETL COMPLETADO")
    print(f"Base de datos: {BASE_DATOS_SQLITE}")
    for hoja in excel_file.sheet_names:
        print(f"- {hoja}")
    print("-" * 20)

if __name__ == "__main__":
    main()