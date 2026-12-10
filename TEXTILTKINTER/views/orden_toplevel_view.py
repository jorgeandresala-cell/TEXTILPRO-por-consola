import tkinter as tk
from tkinter import ttk


class OrdenToplevelView(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Órdenes de Producción — Ventana Secundaria")
        self.geometry("820x480")
        self.configure(bg="#e6e6e6")
        self._construir_ui()

    def _construir_ui(self):
        frame_form = tk.LabelFrame(self, text="Nueva Orden de Producción", bg="#e6e6e6", padx=12, pady=10)
        frame_form.pack(fill=tk.X, padx=10, pady=8)

        tk.Label(frame_form, text="N° Orden:", bg="#e6e6e6").grid(row=0, column=0, sticky="e", padx=5, pady=4)
        self.ent_num_orden = tk.Entry(frame_form, width=22)
        self.ent_num_orden.grid(row=0, column=1, sticky="w", padx=5, pady=4)

        tk.Label(frame_form, text="Cliente:", bg="#e6e6e6").grid(row=0, column=2, sticky="e", padx=5, pady=4)
        self.cb_cliente = ttk.Combobox(frame_form, width=32, state="readonly")
        self.cb_cliente.grid(row=0, column=3, sticky="w", padx=5, pady=4)

        tk.Label(frame_form, text="Producto:", bg="#e6e6e6").grid(row=1, column=0, sticky="e", padx=5, pady=4)
        self.cb_producto = ttk.Combobox(frame_form, width=28, state="readonly")
        self.cb_producto.grid(row=1, column=1, sticky="w", padx=5, pady=4)

        tk.Label(frame_form, text="Cantidad:", bg="#e6e6e6").grid(row=1, column=2, sticky="e", padx=5, pady=4)
        self.ent_cantidad = tk.Entry(frame_form, width=15)
        self.ent_cantidad.grid(row=1, column=3, sticky="w", padx=5, pady=4)

        tk.Label(frame_form, text="Prioridad:", bg="#e6e6e6").grid(row=2, column=0, sticky="e", padx=5, pady=4)
        self.cb_prioridad = ttk.Combobox(
            frame_form, width=20, state="readonly",
            values=["Baja", "Media", "Alta", "Urgente"]
        )
        self.cb_prioridad.set("Media")
        self.cb_prioridad.grid(row=2, column=1, sticky="w", padx=5, pady=4)

        tk.Label(frame_form, text="Estado:", bg="#e6e6e6").grid(row=2, column=2, sticky="e", padx=5, pady=4)
        self.cb_estado = ttk.Combobox(
            frame_form, width=20, state="readonly",
            values=["Pendiente", "En producción", "Finalizado", "Entregado"]
        )
        self.cb_estado.set("Pendiente")
        self.cb_estado.grid(row=2, column=3, sticky="w", padx=5, pady=4)

        self.btn_guardar = tk.Button(
            frame_form, text="Guardar Orden", bg="#38a849", fg="white",
            font=("Arial", 9, "bold")
        )
        self.btn_guardar.grid(row=3, column=3, sticky="e", padx=5, pady=8)

        frame_tabla = tk.Frame(self, bg="#e6e6e6", padx=10, pady=5)
        frame_tabla.pack(fill=tk.BOTH, expand=True)

        cols = ("id_orden", "numero_orden", "fecha_emision", "cliente", "producto", "cantidad", "prioridad", "estado_actual")
        self.tree = ttk.Treeview(frame_tabla, columns=cols, show="headings")
        encabezados = {
            "id_orden": ("ID", 55),
            "numero_orden": ("N° Orden", 110),
            "fecha_emision": ("Emisión", 100),
            "cliente": ("Cliente", 180),
            "producto": ("Producto", 170),
            "cantidad": ("Cantidad", 80),
            "prioridad": ("Prioridad", 90),
            "estado_actual": ("Estado", 100),
        }
        for col, (texto, ancho) in encabezados.items():
            self.tree.heading(col, text=texto)
            self.tree.column(col, width=ancho, anchor="w")

        sy = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=sy.set)
        sy.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def cargar_ordenes(self, filas):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for fila in filas:
            self.tree.insert("", tk.END, values=["" if v is None else v for v in fila])