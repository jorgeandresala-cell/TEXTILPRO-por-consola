import tkinter as tk
from tkinter import ttk
from utils.gestor_imagenes import cargar_photoimage


class VisorImagenFrame(ttk.Frame):
    def __init__(self, parent, size=(90, 90), texto_vacio="Sin logo"):
        super().__init__(parent)
        self.size = size
        self.texto_vacio = texto_vacio
        self.foto_actual = None
        self.ruta_actual = None

        self.lbl_preview = tk.Label(
            self,
            text=self.texto_vacio,
            width=14,
            height=4,
            relief="solid",
            bd=1,
            bg="#f7f7f7",
        )
        self.lbl_preview.pack(padx=4, pady=2)

        self.btn_seleccionar = tk.Button(
            self,
            text="Cargar Logo",
            bg="#0088e8",
            fg="white",
            font=("Arial", 8, "bold"),
            cursor="hand2",
        )
        self.btn_seleccionar.pack(pady=2)

    def mostrar_imagen(self, ruta):
        self.ruta_actual = ruta
        foto = cargar_photoimage(ruta, size=self.size)
        if foto:
            self.foto_actual = foto
            self.lbl_preview.configure(image=self.foto_actual, text="", width=0, height=0)
        else:
            self.foto_actual = None
            self.lbl_preview.configure(image="", text=self.texto_vacio, width=14, height=4)


class ClienteViewGUI(ttk.Frame):
    CAMPOS = [
        ("id_cliente", "ClienteID:"),
        ("codigo", "Código:"),
        ("razon_social", "Razón Social:"),
        ("RUC", "RUC / NIT:"),
        ("direccion_fiscal", "Dirección:"),
        ("telefono", "Teléfono:"),
        ("correo_electronico", "Correo:"),
        ("persona_contacto", "Contacto:"),
        ("limite_credito", "Límite Crédito:"),
        ("condiciones_pago", "Cond. Pago:"),
        ("categoria_volumen_compras", "Categoría:"),
        ("ruta_logo", "Ruta Logo:"),
    ]

    def __init__(self, parent):
        super().__init__(parent)
        self.widgets = {}
        self.botones = {}
        self._construir_ui()

    def _construir_ui(self):
        bg_gris = "#e6e6e6"

        panel_izq = tk.Frame(self, bg=bg_gris, padx=15, pady=2)
        panel_izq.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(
            panel_izq,
            text="GESTIÓN DE CLIENTES",
            font=("Arial", 13, "bold"),
            fg="#38a849",
            bg=bg_gris,
        ).pack(pady=2)

        grid_campos = tk.Frame(panel_izq, bg=bg_gris)
        grid_campos.pack(pady=2)

        for idx, (col, etiqueta) in enumerate(self.CAMPOS):
            tk.Label(grid_campos, text=etiqueta, bg=bg_gris, font=("Arial", 9)).grid(
                row=idx, column=0, sticky="e", padx=(4, 8), pady=2
            )
            if col == "condiciones_pago":
                w = ttk.Combobox(
                    grid_campos,
                    width=23,
                    state="readonly",
                    values=["Contado", "15 dias", "30 dias", "36 cuotas", "45 dias", "60 dias", "90 dias"],
                )
                w.set("30 dias")
            elif col == "categoria_volumen_compras":
                w = ttk.Combobox(
                    grid_campos,
                    width=23,
                    state="readonly",
                    values=["BAJA", "MEDIA", "ALTA"],
                )
                w.set("MEDIA")
            else:
                w = tk.Entry(grid_campos, width=26, font=("Arial", 9), relief="solid", bd=1)

            w.grid(row=idx, column=1, sticky="w", pady=2)
            self.widgets[col] = w

        self.visor_logo = VisorImagenFrame(panel_izq, size=(90, 90), texto_vacio="Sin logo")
        self.visor_logo.pack(pady=2)

        frame_btns = tk.Frame(panel_izq, bg=bg_gris)
        frame_btns.pack(pady=2)

        for texto, color, clave in [
            ("Guardar", "#38a849", "guardar"),
            ("Actualizar", "#0088e8", "actualizar"),
            ("Eliminar", "#eb3b28", "eliminar"),
            ("Buscar", "#f59b00", "buscar"),
            ("Limpiar", "#8e9396", "limpiar"),
        ]:
            btn = tk.Button(
                frame_btns,
                text=texto,
                bg=color,
                fg="white",
                font=("Arial", 9, "bold"),
                width=9,
                cursor="hand2",
            )
            btn.pack(side=tk.LEFT, padx=2, pady=2)
            self.botones[clave] = btn

        panel_der = tk.Frame(self, bg=bg_gris, padx=12, pady=2)
        panel_der.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tk.Label(panel_der, text="LISTA DE CLIENTES", font=("Arial", 12), bg=bg_gris).pack(pady=2)

        frame_tree = tk.Frame(panel_der, bg=bg_gris)
        frame_tree.pack(fill=tk.BOTH, expand=True, pady=2)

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
        self.visor_logo.mostrar_imagen(datos.get("ruta_logo"))

    def limpiar(self):
        for w in self.widgets.values():
            if isinstance(w, ttk.Combobox):
                w.set("")
            else:
                w.delete(0, tk.END)
        self.visor_logo.mostrar_imagen(None)

    def cargar_tabla(self, filas):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for fila in filas:
            self.tree.insert("", tk.END, values=["" if v is None else v for v in fila])