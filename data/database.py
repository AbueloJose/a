import sqlite3
from config import DB_PATH

class DatabaseConnection:
    def get_connection(self):
        conn = sqlite3.connect(DB_PATH)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        # Tablas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS almacenes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_local TEXT NOT NULL,
                galeria TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                familia TEXT,
                sub_familia TEXT,
                medida_dimension REAL,
                precio_base REAL DEFAULT 0.0
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventario (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                producto_id INTEGER,
                almacen_id INTEGER,
                cantidad REAL DEFAULT 0.0,
                FOREIGN KEY(producto_id) REFERENCES productos(id),
                FOREIGN KEY(almacen_id) REFERENCES almacenes(id),
                UNIQUE(producto_id, almacen_id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
                tipo_movimiento TEXT,
                producto_id INTEGER,
                origen TEXT,
                destino TEXT,
                cantidad REAL,
                usuario TEXT DEFAULT 'admin',
                notas TEXT,
                FOREIGN KEY(producto_id) REFERENCES productos(id)
            )
        """)

        # Insertar Locales por defecto si no existen
        cursor.execute("SELECT count(*) FROM almacenes")
        if cursor.fetchone()[0] == 0:
            print("Creando locales iniciales...")
            locales = [
                ("Local 1", "Galería Aceros"), ("Local 2", "Galería Aceros"), ("Local 3", "Galería Aceros"),
                ("Local A", "Galería Udam"), ("Local B", "Galería Udam"), ("Local C", "Galería Udam"), ("Local D", "Galería Udam")
            ]
            cursor.executemany("INSERT INTO almacenes (nombre_local, galeria) VALUES (?, ?)", locales)

        conn.commit()
        conn.close()