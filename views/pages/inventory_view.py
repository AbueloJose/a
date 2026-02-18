import customtkinter as ctk
from tkinter import ttk
from controllers.stock_controller import StockController
from config import GALERIAS

class InventoryView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.ctrl = StockController()
        
        # --- FILTROS ---
        fr = ctk.CTkFrame(self)
        fr.pack(fill="x", padx=10, pady=10)
        
        self.src = ctk.CTkEntry(fr, placeholder_text="Buscar material...")
        self.src.pack(side="left", expand=True, fill="x")
        self.src.bind("<KeyRelease>", self.load)
        
        self.c_gal = ctk.CTkComboBox(fr, values=["TODAS"]+GALERIAS, command=self.upd_loc)
        self.c_gal.pack(side="left", padx=5)
        self.c_loc = ctk.CTkComboBox(fr, values=["TODOS"], command=self.load)
        self.c_loc.pack(side="left", padx=5)

        # --- TABLA ---
        # Definición de columnas
        cols = ("id", "prod", "med", "fam", "sub", "gal", "loc", "stock")
        
        self.tree = ttk.Treeview(self, columns=cols, show="headings")
        
        # Encabezados
        self.tree.heading("id", text="ID")
        self.tree.heading("prod", text="DESCRIPCIÓN TÉCNICA")
        self.tree.heading("med", text="MEDIDA") 
        self.tree.heading("fam", text="FAMILIA")
        self.tree.heading("sub", text="MATERIAL")
        self.tree.heading("gal", text="GALERÍA")
        self.tree.heading("loc", text="LOCAL")
        self.tree.heading("stock", text="STOCK")

        # --- ANCHOS AJUSTADOS PARA LOS NUEVOS NOMBRES ---
        self.tree.column("id", width=30, anchor="center")
        self.tree.column("prod", width=300) # Más ancho para ver el nombre completo
        self.tree.column("med", width=60, anchor="center") 
        self.tree.column("fam", width=120)
        self.tree.column("sub", width=100)
        self.tree.column("gal", width=100)
        self.tree.column("loc", width=100)
        self.tree.column("stock", width=60, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load()

    def upd_loc(self, val):
        vals = ["TODOS"]
        if val != "TODAS": vals += self.ctrl.get_locales_by_galeria(val)
        self.c_loc.configure(values=vals)
        self.c_loc.set("TODOS")
        self.load()

    def load(self, _=None):
        for i in self.tree.get_children(): self.tree.delete(i)
        
        rows = self.ctrl.get_all_inventory(self.c_gal.get(), self.c_loc.get(), self.src.get())
        
        for r in rows:
            # Convertimos la tupla a lista para poder modificarla
            fila = list(r)
            
            # --- AQUÍ QUITAMOS EL DECIMAL ---
            # El stock está en la última posición (índice 7)
            # Lo convertimos a entero (int) para que se vea "10" en vez de "10.0"
            fila[7] = int(fila[7])
            
            self.tree.insert("", "end", values=fila)