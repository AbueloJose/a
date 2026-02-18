import sqlite3
from config import DB_PATH

class StockController:
    def get_conn(self):
        return sqlite3.connect(DB_PATH)

    def get_historial_movimientos(self):
        """Obtiene todo el historial ordenado por fecha."""
        conn = self.get_conn()
        cursor = conn.cursor()
        
        query = """
            SELECT m.id, m.fecha, m.tipo_movimiento, p.nombre, m.origen, m.destino, m.cantidad, m.notas
            FROM movimientos m
            JOIN productos p ON m.producto_id = p.id
            ORDER BY m.fecha DESC
        """
        
        cursor.execute(query)
        data = cursor.fetchall()
        conn.close()
        return data

    def registrar_movimiento(self, tipo_operacion, prod_id, origen_id, destino_id, cant, nota):
        conn = self.get_conn()
        cursor = conn.cursor()
        
        # --- NOTAS AUTOMÁTICAS ---
        if not nota or nota.strip() == "":
            if tipo_operacion == "Venta": nota = "Venta Realizada"
            elif tipo_operacion == "Traslado": nota = "Traslado Interno"
            elif tipo_operacion == "Ingreso": nota = "Reposición de Stock"
        
        try:
            nom_orig = ""
            nom_dest = ""

            # --- CASO 1: VENTA (Solo Resta) ---
            if tipo_operacion == "Venta":
                cursor.execute("SELECT cantidad FROM inventario WHERE producto_id=? AND almacen_id=?", (prod_id, origen_id))
                res = cursor.fetchone()
                stock_actual = res[0] if res else 0
                
                if stock_actual < cant:
                    return False, f"Stock insuficiente (Disponible: {int(stock_actual)})"

                cursor.execute("UPDATE inventario SET cantidad = cantidad - ? WHERE producto_id=? AND almacen_id=?", (cant, prod_id, origen_id))
                
                nom_orig = cursor.execute("SELECT nombre_local FROM almacenes WHERE id=?", (origen_id,)).fetchone()[0]
                nom_dest = "CLIENTE EXTERNO"

            # --- CASO 2: TRASLADO (Resta de A y Suma a B) ---
            elif tipo_operacion == "Traslado":
                cursor.execute("SELECT cantidad FROM inventario WHERE producto_id=? AND almacen_id=?", (prod_id, origen_id))
                res = cursor.fetchone()
                stock_actual = res[0] if res else 0
                
                if stock_actual < cant:
                    return False, f"Stock insuficiente (Disponible: {int(stock_actual)})"

                if not destino_id: return False, "Falta destino"

                # Restar Origen
                cursor.execute("UPDATE inventario SET cantidad = cantidad - ? WHERE producto_id=? AND almacen_id=?", (cant, prod_id, origen_id))
                
                # Sumar Destino
                cursor.execute("SELECT id FROM inventario WHERE producto_id=? AND almacen_id=?", (prod_id, destino_id))
                if cursor.fetchone():
                    cursor.execute("UPDATE inventario SET cantidad = cantidad + ? WHERE producto_id=? AND almacen_id=?", (cant, prod_id, destino_id))
                else:
                    cursor.execute("INSERT INTO inventario (producto_id, almacen_id, cantidad) VALUES (?, ?, ?)", (prod_id, destino_id, cant))

                nom_orig = cursor.execute("SELECT nombre_local FROM almacenes WHERE id=?", (origen_id,)).fetchone()[0]
                nom_dest = cursor.execute("SELECT nombre_local FROM almacenes WHERE id=?", (destino_id,)).fetchone()[0]

            # --- CASO 3: INGRESO (Solo Suma - REPOSICIÓN) ---
            # Este es el que usaremos desde el botón "+ Producto" -> "Reponer"
            elif tipo_operacion == "Ingreso":
                # Aquí 'origen_id' es el almacén donde entra la mercadería
                cursor.execute("SELECT id FROM inventario WHERE producto_id=? AND almacen_id=?", (prod_id, origen_id))
                if cursor.fetchone():
                    cursor.execute("UPDATE inventario SET cantidad = cantidad + ? WHERE producto_id=? AND almacen_id=?", (cant, prod_id, origen_id))
                else:
                    cursor.execute("INSERT INTO inventario (producto_id, almacen_id, cantidad) VALUES (?, ?, ?)", (prod_id, origen_id, cant))
                
                nom_orig = "PROVEEDOR / COMPRA"
                nom_dest = cursor.execute("SELECT nombre_local FROM almacenes WHERE id=?", (origen_id,)).fetchone()[0]

            # 4. Registrar Historial
            cursor.execute("""
                INSERT INTO movimientos (tipo_movimiento, producto_id, origen, destino, cantidad, notas) 
                VALUES (?, ?, ?, ?, ?, ?)
            """, (tipo_operacion, prod_id, nom_orig, nom_dest, cant, nota))
            
            conn.commit()
            return True, "Movimiento registrado con éxito"

        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            conn.close()

    # --- Métodos de consulta ---
    def get_all_inventory(self, galeria=None, local=None, search=None):
        conn = self.get_conn()
        cursor = conn.cursor()
        query = """
            SELECT p.id, p.nombre, p.medida_dimension, p.familia, p.sub_familia, a.galeria, a.nombre_local, i.cantidad
            FROM inventario i
            JOIN productos p ON i.producto_id = p.id
            JOIN almacenes a ON i.almacen_id = a.id
            WHERE 1=1
        """
        params = []
        if galeria and galeria != "TODAS":
            query += " AND a.galeria = ?"
            params.append(galeria)
        if local and local != "TODOS":
            query += " AND a.nombre_local = ?"
            params.append(local)
        if search:
            query += " AND p.nombre LIKE ?"
            params.append(f"%{search}%")
        cursor.execute(query, params)
        data = cursor.fetchall()
        conn.close()
        return data

    def get_locales_by_galeria(self, galeria):
        conn = self.get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT nombre_local FROM almacenes WHERE galeria=?", (galeria,))
        data = [r[0] for r in cursor.fetchall()]
        conn.close()
        return data

    def get_local_id_by_name(self, galeria, nombre):
        conn = self.get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM almacenes WHERE galeria=? AND nombre_local=?", (galeria, nombre))
        res = cursor.fetchone()
        conn.close()
        return res[0] if res else None

    def get_products_simple(self):
        conn = self.get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre FROM productos ORDER BY nombre ASC")
        data = [f"{r[0]} - {r[1]}" for r in cursor.fetchall()]
        conn.close()
        return data