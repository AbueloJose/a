import customtkinter as ctk
from tkinter import ttk
from controllers.stock_controller import StockController
from views.dialogs.movement_dialog import MovementDialog

class MovementsView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        self.ctrl = StockController()
        self.ventana_movimientos = None 
        
        # --- ENCABEZADO SUPERIOR ---
        head = ctk.CTkFrame(self, fg_color="transparent")
        head.pack(fill="x", padx=10, pady=10)
        
        # Título a la izquierda
        ctk.CTkLabel(head, text="HISTORIAL DE MOVIMIENTOS", font=("Arial", 20, "bold")).pack(side="left")
        
        # Botón a la derecha
        ctk.CTkButton(head, text="+ NUEVO MOVIMIENTO", command=self.open_dialog, 
                      fg_color="#E0a800", text_color="black", font=("Arial", 12, "bold")).pack(side="right")

        # --- TABLA ---
        cols = ("fecha", "tipo", "prod", "org", "dest", "cant", "nota")
        self.tree = ttk.Treeview(self, columns=cols, show="headings")
        
        self.tree.heading("fecha", text="FECHA / HORA")
        self.tree.heading("tipo", text="TIPO")
        self.tree.heading("prod", text="PRODUCTO")
        self.tree.heading("org", text="ORIGEN")
        self.tree.heading("dest", text="DESTINO")
        self.tree.heading("cant", text="CANT.")
        self.tree.heading("nota", text="NOTAS")
        
        self.tree.column("fecha", width=140)
        self.tree.column("tipo", width=100)
        self.tree.column("prod", width=220)
        self.tree.column("org", width=120)
        self.tree.column("dest", width=120)
        self.tree.column("cant", width=60, anchor="center")
        
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_data()

    def load_data(self):
        """Carga todo el historial sin filtros"""
        for i in self.tree.get_children(): self.tree.delete(i)
        
        data = self.ctrl.get_historial_movimientos()
        
        for row in data:
            vals = list(row[1:])
            vals[5] = int(vals[5]) # Quitar decimales visualmente
            self.tree.insert("", "end", values=vals)

    def open_dialog(self):
        if self.ventana_movimientos is None or not self.ventana_movimientos.winfo_exists():
            self.ventana_movimientos = MovementDialog(self, self.load_data)
        else:
            self.ventana_movimientos.lift()
            self.ventana_movimientos.focus_force()