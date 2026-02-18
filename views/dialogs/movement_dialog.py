import customtkinter as ctk
from controllers.stock_controller import StockController
from config import GALERIAS

class MovementDialog(ctk.CTkToplevel):
    def __init__(self, parent, on_close_callback):
        super().__init__(parent)
        self.on_close = on_close_callback
        self.ctrl = StockController()
        
        self.title("Registrar Movimiento")
        self.geometry("550x650") 
        self.resizable(False, True)
        
        self.transient(parent)
        self.lift()
        self.grab_set()

        ctk.CTkLabel(self, text="SALIDA O TRASLADO", font=("Arial", 18, "bold")).pack(pady=15)

        # --- TIPO DE ACCIÓN (Solo 2 botones) ---
        self.tipo_var = ctk.StringVar(value="Venta")
        
        frm_tipo = ctk.CTkFrame(self)
        frm_tipo.pack(fill="x", padx=20, pady=5)
        
        # Botón Venta
        self.rb_venta = ctk.CTkRadioButton(frm_tipo, text="VENTA (Salida)", variable=self.tipo_var, value="Venta", command=self.ui_mode, fg_color="#D9534F")
        self.rb_venta.pack(side="left", padx=40, pady=10)
        
        # Botón Traslado
        self.rb_tras = ctk.CTkRadioButton(frm_tipo, text="TRASLADO (Interno)", variable=self.tipo_var, value="Traslado", command=self.ui_mode, fg_color="#1F6AA5")
        self.rb_tras.pack(side="left", padx=20, pady=10)

        # --- CAMPOS ---
        self.frm = ctk.CTkFrame(self, fg_color="transparent")
        self.frm.pack(fill="both", expand=True, padx=20, pady=5)

        ctk.CTkLabel(self.frm, text="Producto:").pack(anchor="w")
        self.c_prod = ctk.CTkComboBox(self.frm, values=self.ctrl.get_products_simple(), width=400)
        self.c_prod.pack(pady=5)

        # ORIGEN
        self.lbl_origen = ctk.CTkLabel(self.frm, text="Desde (Origen):") 
        self.lbl_origen.pack(anchor="w", pady=(10,0))
        
        f_org = ctk.CTkFrame(self.frm, fg_color="transparent")
        f_org.pack(fill="x")
        self.c_g1 = ctk.CTkComboBox(f_org, values=GALERIAS, width=150, command=self.upd_l1)
        self.c_g1.pack(side="left", padx=2)
        self.c_l1 = ctk.CTkComboBox(f_org, values=["..."], width=150)
        self.c_l1.pack(side="left", padx=2)

        # DESTINO (Solo para Traslado)
        self.lbl_dest = ctk.CTkLabel(self.frm, text="Hacia (Destino):")
        self.f_dest = ctk.CTkFrame(self.frm, fg_color="transparent")
        self.c_g2 = ctk.CTkComboBox(self.f_dest, values=GALERIAS, width=150, command=self.upd_l2)
        self.c_g2.pack(side="left", padx=2)
        self.c_l2 = ctk.CTkComboBox(self.f_dest, values=["..."], width=150)
        self.c_l2.pack(side="left", padx=2)

        ctk.CTkLabel(self.frm, text="Cantidad:").pack(anchor="w", pady=(10,0))
        self.cant = ctk.CTkEntry(self.frm, width=100)
        self.cant.pack(anchor="w", pady=5)

        ctk.CTkLabel(self.frm, text="Nota (Opcional):").pack(anchor="w")
        self.nota = ctk.CTkEntry(self.frm, width=400, placeholder_text="Dejar vacío para nota automática")
        self.nota.pack(pady=5)

        # --- ZONA DE ERRORES Y BOTÓN ---
        self.lbl_error = ctk.CTkLabel(self, text="", text_color="#FF5555", font=("Arial", 12, "bold"))
        self.lbl_error.pack(pady=5)

        self.btn = ctk.CTkButton(self, text="PROCESAR", command=self.save, height=45, font=("Arial", 13, "bold"))
        self.btn.pack(side="bottom", pady=20, padx=20, fill="x")

        # Init
        self.upd_l1(GALERIAS[0])
        self.upd_l2(GALERIAS[0])
        self.ui_mode()

    def ui_mode(self):
        modo = self.tipo_var.get()
        
        # Reiniciar visibilidad destino
        self.lbl_dest.pack_forget()
        self.f_dest.pack_forget()

        if modo == "Venta":
            self.btn.configure(text="REGISTRAR VENTA", fg_color="#D9534F", hover_color="#c9302c")
        
        elif modo == "Traslado":
            self.lbl_dest.pack(anchor="w", pady=(10,0))
            self.f_dest.pack(fill="x")
            self.btn.configure(text="REALIZAR TRASLADO", fg_color="#1F6AA5", hover_color="#144a75")

    def upd_l1(self, v): 
        self.c_l1.configure(values=self.ctrl.get_locales_by_galeria(v))
        if self.c_l1.cget("values"): self.c_l1.set(self.c_l1.cget("values")[0])
    
    def upd_l2(self, v): 
        self.c_l2.configure(values=self.ctrl.get_locales_by_galeria(v))
        if self.c_l2.cget("values"): self.c_l2.set(self.c_l2.cget("values")[0])

    def save(self):
        self.lbl_error.configure(text="")
        
        txt_prod = self.c_prod.get()
        if not txt_prod:
            self.lbl_error.configure(text="❌ Error: Seleccione un producto")
            return

        txt_cant = self.cant.get()
        if not txt_cant or not txt_cant.replace('.', '', 1).isdigit():
            self.lbl_error.configure(text="❌ Error: Ingrese una cantidad válida")
            return
        
        prod_id = txt_prod.split(" - ")[0]
        cant = float(txt_cant)
        
        # ID del primer combo (Origen)
        id_loc1 = self.ctrl.get_local_id_by_name(self.c_g1.get(), self.c_l1.get())
        
        id_loc2 = None
        if self.tipo_var.get() == "Traslado":
            id_loc2 = self.ctrl.get_local_id_by_name(self.c_g2.get(), self.c_l2.get())
            if id_loc1 == id_loc2:
                self.lbl_error.configure(text="❌ Error: El origen y destino son iguales")
                return

        # EJECUTAR
        ok, msg = self.ctrl.registrar_movimiento(self.tipo_var.get(), prod_id, id_loc1, id_loc2, cant, self.nota.get())
        
        if ok:
            self.on_close()
            self.destroy()
        else:
            self.lbl_error.configure(text=f"❌ {msg}")