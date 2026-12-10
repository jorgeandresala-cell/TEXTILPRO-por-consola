import shutil
from pathlib import Path
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk


BASE_DIR = Path(__file__).resolve().parent.parent


def seleccionar_imagen(parent=None):
    ruta = filedialog.askopenfilename(
        parent=parent,
        title="Seleccionar imagen",
        filetypes=[
            ("Imágenes", "*.png *.jpg *.jpeg *.webp"),
            ("Todos los archivos", "*.*"),
        ],
    )
    return ruta if ruta else None


def guardar_imagen_registro(ruta_origen, subcarpeta, identificador, parent=None):
    """Redimensiona opcionalmente, copia la imagen a assets/<subcarpeta>/ y devuelve la ruta relativa."""
    if not ruta_origen:
        return None

    destino_dir = BASE_DIR / "assets" / subcarpeta
    destino_dir.mkdir(parents=True, exist_ok=True)

    ext = Path(ruta_origen).suffix.lower() or ".jpg"
    nombre_archivo = f"{identificador}{ext}"
    ruta_destino = destino_dir / nombre_archivo

    try:
        with Image.open(ruta_origen) as img:
            img = img.convert("RGB") if ext in {".jpg", ".jpeg"} else img
            img.thumbnail((600, 600))
            img.save(ruta_destino)
        return Path("assets") / subcarpeta / nombre_archivo
    except Exception as e:
        messagebox.showerror("Error con imagen", f"No se pudo guardar la imagen:\n{e}", parent=parent)
        return None


def cargar_photoimage(ruta_relativa_o_absoluta, size=(120, 120)):
    """Abre una imagen con Pillow, la ajusta al tamaño indicado y devuelve un ImageTk.PhotoImage."""
    if not ruta_relativa_o_absoluta:
        return None

    ruta_obj = Path(ruta_relativa_o_absoluta)
    if not ruta_obj.is_absolute():
        ruta_obj = BASE_DIR / ruta_obj

    if not ruta_obj.exists():
        return None

    with Image.open(ruta_obj) as img:
        img_copia = img.copy()
        img_copia.thumbnail(size)
        return ImageTk.PhotoImage(img_copia)