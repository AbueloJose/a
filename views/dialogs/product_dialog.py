import customtkinter as ctk
from config import DB_MATERIALES, DB_COLORES, GALERIAS
from utils.helpers import obtener_formatos_validos
from controllers.product_controller import ProductController
from controllers.stock_controller import StockController

class ProductDialog(ctk.CTkToplevel):
    def __init__(self, parent, refresh_cb):
        super().__init__(parent)
        self.title("Gestión de Productos")
        self.geometry("600x750")
        self.resizable(False, True)
        self.transient(parent)
        self.lift()
        self.grab_set()

        self.refresh_cb = refresh_cb
        self.controller = ProductController()
        self.stock_ctrl = StockController()

        # Variables para dimensiones (Modo Nuevo)
        self.entry_dim1 = None
        self.entry_dim2 = None
        self.entry_dim3 = None

        # --- CABECERA ---
        ctk.CTkLabel(self, text="GESTIÓN DE INVENTARIO", font=("Arial", 18, "bold")).pack(pady=10)

        # --- SELECCIÓN DE MODO ---
        self.mode_var = ctk.StringVar(value="Nuevo")
        frm_mode = ctk.CTkFrame(self, fg_color="#2b2b2b")
        frm_mode.pack(fill="x", padx=20, pady=5)

        # Botón Nuevo
        self.rb_nuevo = ctk.CTkRadioButton(frm_mode, text="NUEVO PRODUCTO", variable=self.mode_var, value="Nuevo", command=self.update_ui, fg_color="#1F6AA5")
        self.rb_nuevo.pack(side="left", padx=20, pady=10)

        # Botón Reponer
        self.rb_reponer = ctk.CTkRadioButton(frm_mode, text="REPONER EXISTENTE", variable=self.mode_var, value="Reponer", command=self.update_ui, fg_color="#28A745")
        self.rb_reponer.pack(side="left", padx=20, pady=10)

        # --- CONTENEDOR NUEVO PRODUCTO ---
        self.frm_nuevo = ctk.CTkFrame(self, fg_color="transparent")
        
        # --- CONTENEDOR REPONER ---
        self.frm_reponer = ctk.CTkFrame(self, fg_color="transparent")
        
        # Construimos las interfaces
        self.setup_nuevo_ui()
        self.setup_reponer_ui()

        # --- BOTÓN ACCIÓN ---
        self.lbl_error = ctk.CTkLabel(self, text="", text_color="#FF5555")
        self.lbl_error.pack(pady=(5,0))
        
        self.btn_action = ctk.CTkButton(self, text="GUARDAR PRODUCTO", command=self.save, height=45, font=("Arial", 13, "bold"))
        self.btn_action.pack(pady=20, padx=20, fill="x")

        # Iniciar estado
        self.update_ui()

    def update_ui(self):
        """Alterna entre la vista de creación y reposición"""
        self.lbl_error.configure(text="")
        mode = self.mode_var.get()
        
        if mode == "Nuevo":
            self.frm_reponer.pack_forget()
            self.frm_nuevo.pack(fill="both", expand=True, padx=10)
            self.btn_action.configure(text="CREAR PRODUCTO", fg_color="#1F6AA5", hover_color="#144a75")
        else:
            self.frm_nuevo.pack_forget()
            self.frm_reponer.pack(fill="both", expand=True, padx=10, pady=20)
            self.btn_action.configure(text="AGREGAR STOCK", fg_color="#28A745", hover_color="#218838")

    # ==========================================
    # LÓGICA MODO: NUEVO PRODUCTO (Tu código original)
    # ==========================================
    def setup_nuevo_ui(self):
        frm = self.frm_nuevo
        
        # Familia
        self.crear_fila(frm, "Familia:", 0)
        self.c_fam = ctk.CTkComboBox(frm, values=list(DB_MATERIALES.keys()), width=250, command=self.upd_mat)
        self.c_fam.grid(row=0, column=1, pady=5, padx=5)

        # Material
        self.crear_fila(frm, "Material:", 1)
        self.c_mat = ctk.CTkComboBox(frm, values=["..."], width=250, command=self.upd_col_form)
        self.c_mat.grid(row=1, column=1, pady=5, padx=5)

        # Color
        self.crear_fila(frm, "Color:", 2)
        self.c_col = ctk.CTkComboBox(frm, values=["..."], width=250, command=self.preview)
        self.c_col.grid(row=2, column=1, pady=5, padx=5)

        # Formato
        self.crear_fila(frm, "Formato:", 3)
        self.c_form = ctk.CTkComboBox(frm, values=["..."], width=250, command=self.config_medidas)
        self.c_form.grid(row=3, column=1, pady=5, padx=5)

        # Dimensiones
        ctk.CTkLabel(frm, text="--- Medidas ---", text_color="gray").grid(row=4, column=0, columnspan=2, pady=(10,5))
        self.frm_med = ctk.CTkFrame(frm, fg_color="transparent")
        self.frm_med.grid(row=5, column=0, columnspan=2, sticky="ew")

        # Precio y Stock Inicial
        ctk.CTkLabel(frm, text="Precio Base (S/.):").grid(row=6, column=0, padx=10, pady=5, sticky="w")
        self.entry_precio = ctk.CTkEntry(frm, width=100)
        self.entry_precio.grid(row=6, column=1, pady=5, sticky="w")

        # Checkbox Stock
        self.chk_stock = ctk.CTkCheckBox(frm, text="Ingresar Stock Inicial", command=self.toggle_stock_nuevo)
        self.chk_stock.grid(row=7, column=0, columnspan=2, pady=10)

        self.frm_stock_nuevo = ctk.CTkFrame(frm)
        
        self.c_gal_nuevo = ctk.CTkComboBox(self.frm_stock_nuevo, values=GALERIAS, width=140, command=self.upd_locales_nuevo)
        self.c_gal_nuevo.pack(side="left", padx=2)
        
        self.c_loc_nuevo = ctk.CTkComboBox(self.frm_stock_nuevo, values=["..."], width=140)
        self.c_loc_nuevo.pack(side="left", padx=2)
        
        self.entry_qty_nuevo = ctk.CTkEntry(self.frm_stock_nuevo, width=60, placeholder_text="Cant.")
        self.entry_qty_nuevo.pack(side="left", padx=2)

        # Preview
        ctk.CTkLabel(frm, text="Nombre Generado:", text_color="#1F6AA5").grid(row=9, column=0, columnspan=2, pady=(15,0))
        self.lbl_prev = ctk.CTkLabel(frm, text="...", font=("Arial", 14, "bold"))
        self.lbl_prev.grid(row=10, column=0, columnspan=2)

        # Inicializadores
        self.upd_mat(self.c_fam.get())
        self.upd_locales_nuevo(GALERIAS[0])
        self.toggle_stock_nuevo()

    def crear_fila(self, parent, text, row):
        ctk.CTkLabel(parent, text=text).grid(row=row, column=0, padx=10, sticky="w")

    def upd_mat(self, fam):
        mats = DB_MATERIALES.get(fam, [])
        self.c_mat.configure(values=mats)
        if mats: 
            self.c_mat.set(mats[0])
            self.upd_col_form(mats[0])

    def upd_col_form(self, mat):
        cols = DB_COLORES.get(mat, DB_COLORES["DEFAULT"])
        self.c_col.configure(values=cols)
        self.c_col.set(cols[0])
        forms = obtener_formatos_validos(mat)
        self.c_form.configure(values=forms)
        self.c_form.set(forms[0])
        self.config_medidas(forms[0])

    def config_medidas(self, form):
        for widget in self.frm_med.winfo_children(): widget.destroy()
        self.entry_dim1 = self.entry_dim2 = self.entry_dim3 = None
        
        if "Plancha" in form:
            self.mk_entry("Espesor (mm)", 0, "10")
            self.mk_entry("Ancho (mm)", 1, "1000")
            self.mk_entry("Largo (mm)", 2, "2000")
        elif "Barra" in form:
            lbl = "Diámetro" if "Redonda" in form else "Lado"
            self.mk_entry(f"{lbl} (mm)", 0, "50")
            self.mk_entry("Largo (mm)", 2, "1000")
        elif "Bocina" in form:
            self.mk_entry("Ø Exterior", 0, "OD")
            self.mk_entry("Ø Interior", 1, "ID")
            self.mk_entry("Largo (mm)", 2, "300")
        elif "Rollo" in form or "Cordón" in form:
            lbl = "Diámetro" if "Cordón" in form else "Espesor"
            self.mk_entry(lbl, 0, "2")
            if "Rollo" in form: self.mk_entry("Ancho (m)", 1, "1.2")
        self.preview()

    def mk_entry(self, txt, pos, holder):
        f = ctk.CTkFrame(self.frm_med, fg_color="transparent")
        f.pack(side="left", expand=True, fill="x", padx=2)
        ctk.CTkLabel(f, text=txt, font=("Arial", 11)).pack(anchor="w")
        e = ctk.CTkEntry(f, placeholder_text=holder)
        e.pack(fill="x")
        e.bind("<KeyRelease>", self.preview)
        if pos==0: self.entry_dim1=e
        elif pos==1: self.entry_dim2=e
        elif pos==2: self.entry_dim3=e

    def preview(self, _=None):
        mat = self.c_mat.get()
        col = self.c_col.get().split(" ")[0]
        fmt = self.c_form.get().split(" ")[0]
        d1 = self.entry_dim1.get() if self.entry_dim1 else "?"
        d2 = self.entry_dim2.get() if self.entry_dim2 else "?"
        d3 = self.entry_dim3.get() if self.entry_dim3 else "?"
        
        medidas = ""
        if "Plancha" in fmt: medidas = f"e={d1}mm ({d2}x{d3})"
        elif "Barra" in fmt: medidas = f"Ø{d1}mm x {d3}mm"
        elif "Bocina" in fmt: medidas = f"OD={d1}/ID={d2} x {d3}mm"
        elif "Rollo" in fmt: medidas = f"e={d1}mm x {d2}m"
        
        self.medida_principal = d1 
        full = f"{fmt} {mat} {col} {medidas}"
        self.lbl_prev.configure(text=full)
        return full

    def upd_locales_nuevo(self, gal):
        locs = self.stock_ctrl.get_locales_by_galeria(gal)
        self.c_loc_nuevo.configure(values=locs)
        self.c_loc_nuevo.set(locs[0] if locs else "")

    def toggle_stock_nuevo(self):
        if self.chk_stock.get(): self.frm_stock_nuevo.grid(row=8, column=0, columnspan=2)
        else: self.frm_stock_nuevo.grid_forget()

    # ==========================================
    # LÓGICA MODO: REPONER (Simplificada)
    # ==========================================
    def setup_reponer_ui(self):
        frm = self.frm_reponer
        
        ctk.CTkLabel(frm, text="Producto a Reponer:").pack(anchor="w")
        self.c_prod_repo = ctk.CTkComboBox(frm, values=self.stock_ctrl.get_products_simple(), width=400)
        self.c_prod_repo.pack(pady=5)
        
        ctk.CTkLabel(frm, text="Ingresar Stock en:").pack(anchor="w", pady=(15,0))
        
        f_loc = ctk.CTkFrame(frm, fg_color="transparent")
        f_loc.pack(fill="x", pady=5)
        
        self.c_gal_repo = ctk.CTkComboBox(f_loc, values=GALERIAS, width=190, command=self.upd_locales_repo)
        self.c_gal_repo.pack(side="left", padx=(0,10))
        
        self.c_loc_repo = ctk.CTkComboBox(f_loc, values=["..."], width=190)
        self.c_loc_repo.pack(side="left")
        
        ctk.CTkLabel(frm, text="Cantidad a Ingresar:").pack(anchor="w", pady=(15,0))
        self.entry_qty_repo = ctk.CTkEntry(frm, width=150)
        self.entry_qty_repo.pack(anchor="w", pady=5)
        
        # Init
        self.upd_locales_repo(GALERIAS[0])

    def upd_locales_repo(self, gal):
        locs = self.stock_ctrl.get_locales_by_galeria(gal)
        self.c_loc_repo.configure(values=locs)
        if locs: self.c_loc_repo.set(locs[0])

    # ==========================================
    # GUARDADO FINAL (Centralizado)
    # ==========================================
    def save(self):
        self.lbl_error.configure(text="")
        mode = self.mode_var.get()

        if mode == "Nuevo":
            # --- GUARDAR NUEVO PRODUCTO ---
            nombre = self.preview()
            if "?" in nombre: 
                self.lbl_error.configure(text="❌ Complete las dimensiones")
                return
            
            loc_id = None
            loc_nom = ""
            qty = 0
            if self.chk_stock.get():
                try: qty = float(self.entry_qty_nuevo.get())
                except: 
                    self.lbl_error.configure(text="❌ Cantidad inválida")
                    return
                loc_id = self.stock_ctrl.get_local_id_by_name(self.c_gal_nuevo.get(), self.c_loc_nuevo.get())
                loc_nom = f"{self.c_loc_nuevo.get()} ({self.c_gal_nuevo.get()})"

            data = {
                'nombre': nombre,
                'familia': self.c_fam.get(),
                'sub_familia': self.c_mat.get(),
                'medida': self.medida_principal,
                'precio': float(self.entry_precio.get() or 0),
                'stock_inicial': qty,
                'almacen_inicial_id': loc_id,
                'almacen_inicial_nombre': loc_nom
            }
            
            ok, msg = self.controller.create_product(data)
            if ok:
                self.refresh_cb()
                self.destroy()
            else:
                self.lbl_error.configure(text=f"❌ {msg}")
        
        else:
            # --- GUARDAR REPOSICIÓN (INGRESO) ---
            txt_prod = self.c_prod_repo.get()
            if not txt_prod:
                self.lbl_error.configure(text="❌ Seleccione un producto")
                return
            
            prod_id = txt_prod.split(" - ")[0]
            
            try: qty = float(self.entry_qty_repo.get())
            except:
                 self.lbl_error.configure(text="❌ Cantidad inválida")
                 return
            
            loc_id = self.stock_ctrl.get_local_id_by_name(self.c_gal_repo.get(), self.c_loc_repo.get())
            
            # Usamos registrar_movimiento con tipo "Ingreso"
            ok, msg = self.stock_ctrl.registrar_movimiento("Ingreso", prod_id, loc_id, None, qty, "Reposición desde Ficha Producto")
            
            if ok:
                self.refresh_cb()
                self.destroy()
            else:
                self.lbl_error.configure(text=f"❌ {msg}")