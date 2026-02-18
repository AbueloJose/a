import customtkinter as ctk
from reports.excel_exporter import exportar_excel
from reports.pdf_generator import generar_pdf
import os

class ReportsView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")
        ctk.CTkLabel(self, text="REPORTES", font=("Arial", 20)).pack(pady=20)
        
        ctk.CTkButton(self, text="Excel", command=self.xls, fg_color="green").pack(pady=10)
        ctk.CTkButton(self, text="PDF", command=self.pdf, fg_color="red").pack(pady=10)
        self.lbl = ctk.CTkLabel(self, text="")
        self.lbl.pack()

    def xls(self):
        ok, p = exportar_excel()
        self.msg(ok, p)

    def pdf(self):
        ok, p = generar_pdf()
        self.msg(ok, p)

    def msg(self, ok, p):
        self.lbl.configure(text=f"Guardado: {p}" if ok else f"Error: {p}")
        if ok: os.startfile(p)