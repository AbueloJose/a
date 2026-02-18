import pandas as pd
import sqlite3
from config import DB_PATH
import os

def exportar_excel():
    conn = sqlite3.connect(DB_PATH)
    
    # Seleccionamos las columnas que queremos ver
    query = """
        SELECT 
            p.nombre as 'Descripción', 
            p.familia as 'Familia',
            p.sub_familia as 'Material',
            a.galeria as 'Ubicación', 
            a.nombre_local as 'Local', 
            i.cantidad as 'Stock', 
            p.precio_base as 'Precio Unit.'
        FROM inventario i
        JOIN productos p ON i.producto_id = p.id
        JOIN almacenes a ON i.almacen_id = a.id
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # Ruta de guardado (Escritorio o carpeta de usuario)
    path = os.path.join(os.path.expanduser("~"), "Inventario_Stock.xlsx")
    
    # NOTA: Se eliminó el cálculo de "Total" monetario para evitar confusiones.
    
    try:
        df.to_excel(path, index=False)
        return True, path
    except Exception as e:
        return False, str(e)