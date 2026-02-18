import os

# --- RUTAS ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(BASE_DIR, "assets", "db")
DB_PATH = os.path.join(DB_DIR, "sistema_stock.db")
os.makedirs(DB_DIR, exist_ok=True)

# --- COLORES DE INTERFAZ ---
COLOR_PRIMARY = "#1F6AA5"
COLOR_BG = "#2B2B2B"

# --- DATOS DEL NEGOCIO (AQUÍ ESTÁ EL CAMBIO) ---
GALERIAS = ["Galería Aceros", "Galería Udam", "Tienda Central"]

# --- BASE DE DATOS DE MATERIALES TÉCNICOS ---
DB_MATERIALES = {
    "Plásticos de Ingeniería": [
        "Nylon 6.0", "Nylon Moly (Lubricado)", "Teflón (PTFE)", 
        "Acetal (POM)", "Polietileno UHMW", "Polietileno HDPE", 
        "Polipropileno (PP)", "PVC Industrial", "Poliuretano (PU)"
    ],
    "Aislamientos y Laminados": [
        "Baquelita", "Celerón", "Fibra de Vidrio (G10)", "Micanita"
    ],
    "Cauchos y Elastómeros": [
        "Neopreno", "Nitrilo (Buna-N)", "Viton", "Silicona", "SBR"
    ]
}

DB_COLORES = {
    "Nylon 6.0": ["Natural (Blanco)", "Negro", "Azul"],
    "Nylon Moly (Lubricado)": ["Gris Oscuro", "Negro"],
    "Teflón (PTFE)": ["Blanco Virgen", "Carga Bronce", "Carga Carbón"],
    "Acetal (POM)": ["Blanco", "Negro"],
    "Polietileno UHMW": ["Verde", "Blanco", "Negro", "Azul"],
    "Polietileno HDPE": ["Blanco", "Negro", "Rojo", "Amarillo"],
    "Baquelita": ["Marrón", "Rojo Caoba", "Negro"],
    "Celerón": ["Marrón"],
    "DEFAULT": ["Negro", "Blanco", "Gris", "Rojo", "Azul", "Transparente"]
}