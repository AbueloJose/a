from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import sqlite3
from config import DB_PATH
import os
from datetime import datetime

def generar_pdf():
    path = os.path.join(os.path.expanduser("~"), f"Reporte_{datetime.now().strftime('%Y%m%d')}.pdf")
    c = canvas.Canvas(path, pagesize=A4)
    
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 800, "Reporte de Inventario")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.nombre, a.nombre_local, i.cantidad 
        FROM inventario i JOIN productos p ON i.producto_id = p.id 
        JOIN almacenes a ON i.almacen_id = a.id
    """)
    data = cursor.fetchall()
    conn.close()
    
    y = 750
    c.setFont("Helvetica", 12)
    for row in data:
        linea = f"{row[0]} - {row[1]}: {row[2]} und."
        c.drawString(50, y, linea)
        y -= 20
        if y < 50:
            c.showPage()
            y = 800
            
    c.save()
    return True, path