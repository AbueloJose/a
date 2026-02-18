import sqlite3
from config import DB_PATH

class ProductController:
    def create_product(self, data):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO productos (nombre, familia, sub_familia, medida_dimension, precio_base) VALUES (?, ?, ?, ?, ?)",
                           (data['nombre'], data['familia'], data['sub_familia'], data['medida'], data['precio']))
            pid = cursor.lastrowid
            
            # Stock Inicial
            if data['stock_inicial'] > 0 and data['almacen_inicial_id']:
                cursor.execute("INSERT INTO inventario (producto_id, almacen_id, cantidad) VALUES (?, ?, ?)",
                               (pid, data['almacen_inicial_id'], data['stock_inicial']))
                
                cursor.execute("INSERT INTO movimientos (tipo_movimiento, producto_id, destino, cantidad, notas) VALUES (?, ?, ?, ?, ?)",
                               ('Entrada', pid, data['almacen_inicial_nombre'], data['stock_inicial'], 'Stock Inicial'))
            
            conn.commit()
            return True, "Producto Guardado"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            conn.close()