import customtkinter as ctk
from views.dialogs.product_dialog import ProductDialog

class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, nav_cb):
        super().__init__(parent, width=200, corner_radius=0)
        self.nav_cb = nav_cb
        
        ctk.CTkLabel(self, text="STOCK APP", font=("Arial", 20, "bold")).pack(pady=30)
        
        self.btn("Inventario", "inventory")
        self.btn("Movimientos", "movements")
        self.btn("Reportes", "reports")
        
        ctk.CTkButton(self, text="+ PRODUCTO", fg_color="green", command=self.new_prod).pack(pady=30, padx=10)

    def btn(self, t, v):
        ctk.CTkButton(self, text=t, fg_color="transparent", border_width=1, command=lambda: self.nav_cb(v)).pack(pady=5, padx=10)

    def new_prod(self):
        ProductDialog(self, lambda: print("Refrescar")).grab_set()