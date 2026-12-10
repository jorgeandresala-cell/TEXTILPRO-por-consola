import tkinter as tk
from tkinter import ttk


class PrincipalViewGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("TEXTILPRO — Interfaz Gráfica Tkinter")
        self.root.geometry("1240x680")
        self.root.configure(bg="#e6e6e6")

        estilo = ttk.Style(self.root)
        estilo.theme_use("clam")
        estilo.configure("TNotebook.Tab", padding=[14, 6], font=("Arial", 9, "bold"))

        self._construir_ui()

    def _construir_ui(self):
        barra = tk.Frame(self.root, bg="#2c3e50", padx=10, pady=6)
        barra.pack(side=tk.TOP, fill=tk.X)

        tk.Label(
            barra, text="TEXTILPRO CRUD", fg="white", bg="#2c3e50",
            font=("Arial", 11, "bold")
        ).pack(side=tk.LEFT)

        self.btn_ordenes = tk.Button(
            barra, text="Órdenes de Producción (Toplevel)",
            bg="#0088e8", fg="white", font=("Arial", 9, "bold"), cursor="hand2"
        )
        self.btn_ordenes.pack(side=tk.RIGHT, padx=4)

        self.btn_exportar = tk.Button(
            barra, text="Exportar Pestaña a CSV",
            bg="#38a849", fg="white", font=("Arial", 9, "bold"), cursor="hand2"
        )
        self.btn_exportar.pack(side=tk.RIGHT, padx=4)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=6, pady=6)