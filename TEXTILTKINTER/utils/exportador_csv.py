import csv
from tkinter import filedialog, messagebox


def exportar_treeview_a_csv(tree, parent=None):
    filas = [tree.item(item, "values") for item in tree.get_children()]
    if not filas:
        messagebox.showwarning("Exportar CSV", "No hay filas en la tabla actual para exportar.", parent=parent)
        return

    ruta = filedialog.asksaveasfilename(
        parent=parent,
        title="Guardar archivo CSV",
        defaultextension=".csv",
        filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")],
    )
    if not ruta:
        return

    encabezados = [tree.heading(col, "text") for col in tree["columns"]]
    try:
        with open(ruta, mode="w", newline="", encoding="utf-8-sig") as archivo:
            writer = csv.writer(archivo, delimiter=";")
            writer.writerow(encabezados)
            writer.writerows(filas)
        messagebox.showinfo("Exportar CSV", f"Datos guardados en:\n{ruta}", parent=parent)
    except Exception as e:
        messagebox.showerror("Error al exportar", str(e), parent=parent)