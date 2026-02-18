import customtkinter as ctk
from views.sidebar import Sidebar
from views.pages.inventory_view import InventoryView
from views.pages.movements_view import MovementsView
from views.pages.reports_view import ReportsView

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Stock")
        self.geometry("1000x600")
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = Sidebar(self, self.nav)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.area = ctk.CTkFrame(self, fg_color="transparent")
        self.area.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.view = None
        self.nav("inventory")

    def nav(self, name):
        if self.view: self.view.destroy()
        
        if name == "inventory": self.view = InventoryView(self.area)
        elif name == "movements": self.view = MovementsView(self.area)
        elif name == "reports": self.view = ReportsView(self.area)
        
        self.view.pack(fill="both", expand=True)