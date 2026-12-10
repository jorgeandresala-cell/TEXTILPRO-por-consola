import tkinter as tk
from tkinter import ttk


class EmpleadoViewGUI(ttk.Frame):
    CAMPOS = [
        ("id_empleado", "EmpleadoID:"),
        ("numero_empleado", "N° Empleado:"),
        ("nombres", "Nombres:"),
        ("apellidos", "Apellidos:"),
        ("documento_identidad", "Documento:"),
        ("especialidad", "Especialidad:"),
        ("nivel_habilidad", "Nivel:"),
        ("area_asignada", "Área:"),
        ("turno_trabajo", "Turno:"),
        ("fecha_contratacion", "Contratación:"),
        ("productividad_promedio", "Productividad:"),
    ]

    def __init__(self, parent):
        super().__init__(parent)
        self.widgets = {}
        self.botones = {}
        self._construir_ui()

    def _construir_ui(self):
        bg_gris = "#e6e6e6"

        panel_izq = tk.Frame(self, bg=bg_gris, padx=15, pady=12)
        panel_izq.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(
            panel_izq, text="GESTIÓN DE EMPLEADOS",
            font=("Arial", 13, "bold"), fg="#38a849", bg=bg_gris
        ).pack(pady=(0, 10))

        grid_campos = tk.Frame(panel_izq, bg=bg_gris)
        grid_campos.pack()

        for idx, (col, etiqueta) in enumerate(self.CAMPOS):
            tk.Label(grid_campos, text=etiqueta, bg=bg_gris, font=("Arial", 9)).grid(
                row=idx, column=0, sticky="e", padx=(4, 8), pady=4
            )
            if col == "nivel_habilidad":
                w = ttk.Combobox(grid_campos, width=23, state="readonly", values=["Junior", "Intermedio", "Avanzado", "Senior"])
                w.set("Intermedio")
            elif col == "turno_trabajo":
                w = ttk.Combobox(grid_campos, width=23, state="readonly", values=["Día", "Tarde", "Noche"])
                w.set("Día")
            else:
                w = tk.Entry(grid_campos, width=26, font=("Arial", 9), relief="solid", bd=1)

            w.grid(row=idx, column=1, sticky="w", pady=4)
            self.widgets[col] = w

        frame_btns = tk.Frame(panel_izq, bg=bg_gris)
        frame_btns.pack(pady=14)

        for texto, color, clave in [
            ("Guardar", "#38a849", "guardar"),
            ("Actualizar", "#0088e8", "actualizar"),
            ("Eliminar", "#eb3b28", "eliminar"),
            ("Buscar", "#f59b00", "buscar"),
            ("Limpiar", "#8e9396", "limpiar"),
        ]:
            btn = tk.Button(
                frame_btns, text=texto, bg=color, fg="white",
                font=("Arial", 9, "bold"), width=9, cursor="hand2"
            )
            btn.pack(side=tk.LEFT, padx=2)
            self.botones[clave] = btn

        panel_der = tk.Frame(self, bg=bg_gris, padx=12, pady=12)
        panel_der.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tk.Label(panel_der, text="LISTA DE EMPLEADOS", font=("Arial", 12), bg=bg_gris).pack(pady=(0, 8))

        frame_tree = tk.Frame(panel_der, bg=bg_gris)
        frame_tree.pack(fill=tk.BOTH, expand=True)

        cols = [c[0] for c in self.CAMPOS]
        self.tree = ttk.Treeview(frame_tree, columns=cols, show="headings")
        for col, etq in self.CAMPOS:
            self.tree.heading(col, text=etq.rstrip(":"))
            self.tree.column(col, width=115, minwidth=75, anchor="w")

        sy = ttk.Scrollbar(frame_tree, orient=tk.VERTICAL, command=self.tree.yview)
        sx = ttk.Scrollbar(frame_tree, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)

        sy.pack(side=tk.RIGHT, fill=tk.Y)
        sx.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def obtener_datos(self):
        return {col: w.get().strip() for col, w in self.widgets.items()}

    def rellenar_datos(self, datos):
        self.limpiar()
        for col, val in datos.items():
            if col not in self.widgets:
                continue
            w = self.widgets[col]
            if isinstance(w, ttk.Combobox):
                w.set(val)
            else:
                w.insert(0, val)

    def limpiar(self):
        for w in self.widgets.values():
            if isinstance(w, ttk.Combobox):
                w.set("")
            else:
                w.delete(0, tk.END)

    def cargar_tabla(self, filas):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for fila in filas:
            self.tree.insert("", tk.END, values=["" if v is None else v for v in fila])