from controlador import ControladorConsola
from modelo import ModeloCRUD
from vista import VistaConsola


CONFIG_MODULOS = [
    {
        "nombre": "Clientes",
        "tabla": "clientes",
        "pk": "id_cliente",
        "campos": [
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
        ],
    },
    {
        "nombre": "Productos",
        "tabla": "productos",
        "pk": "id_producto",
        "campos": [
            ("id_producto", "ProductoID:"),
            ("codigo", "Código:"),
            ("nombre", "Nombre:"),
            ("categoria", "Categoría:"),
            ("subcategoria", "Subcategoría:"),
            ("composicion", "Composición:"),
            ("dimensiones", "Dimensiones:"),
            ("peso", "Peso:"),
            ("colores_disponibles", "Colores:"),
            ("tiempo_estandar_produccion", "Tiempo Est.:"),
            ("costo_objetivo", "Costo Obj.:"),
        ],
    },
    {
        "nombre": "Órdenes de Producción",
        "tabla": "ordenes_produccion",
        "pk": "id_orden",
        "campos": [
            ("id_orden", "OrdenID:"),
            ("numero_orden", "N° Orden:"),
            ("fecha_emision", "Fecha Emisión:"),
            ("id_cliente", "ClienteID:"),
            ("id_producto", "ProductoID:"),
            ("cantidad", "Cantidad:"),
            ("fecha_entrega_comprometida", "Fecha Entrega:"),
            ("prioridad", "Prioridad:"),
            ("estado_actual", "Estado:"),
            ("especificaciones_especiales", "Especificaciones:"),
        ],
    },
    {
        "nombre": "Materias Primas",
        "tabla": "materias_primas",
        "pk": "id_materia",
        "campos": [
            ("id_materia", "MateriaID:"),
            ("codigo", "Código:"),
            ("descripcion", "Descripción:"),
            ("tipo", "Tipo:"),
            ("unidad_medida", "Unidad:"),
            ("proveedor_principal", "Proveedor:"),
            ("pais_origen", "País Origen:"),
            ("precio_unitario", "Precio Unit.:"),
            ("stock_minimo", "Stock Mín.:"),
        ],
    },
    {
        "nombre": "Máquinas",
        "tabla": "maquinas",
        "pk": "id_maquina",
        "campos": [
            ("id_maquina", "MáquinaID:"),
            ("numero_serie", "N° Serie:"),
            ("tipo", "Tipo:"),
            ("marca", "Marca:"),
            ("modelo", "Modelo:"),
            ("anio_fabricacion", "Año:"),
            ("capacidad_produccion_hora", "Cap./Hora:"),
            ("consumo_electrico", "Consumo:"),
            ("ubicacion_planta", "Ubicación:"),
            ("estado", "Estado:"),
            ("fecha_ultimo_mantenimiento", "Últ. Mant.:"),
        ],
    },
    {
        "nombre": "Empleados",
        "tabla": "empleados",
        "pk": "id_empleado",
        "campos": [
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
        ],
    },
]


def main():
    modulos = []
    for cfg in CONFIG_MODULOS:
        columnas = [c[0] for c in cfg["campos"]]
        etiquetas = [c[1] for c in cfg["campos"]]
        modulos.append({
            "nombre": cfg["nombre"],
            "tabla": cfg["tabla"],
            "columnas": columnas,
            "etiquetas": etiquetas,
            "modelo": ModeloCRUD(cfg["tabla"], columnas, cfg["pk"]),
        })

    controlador = ControladorConsola(modulos, VistaConsola())
    controlador.ejecutar()


if __name__ == "__main__":
    main()