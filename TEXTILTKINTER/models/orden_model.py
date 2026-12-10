from conexion import ConexionBD
from utils.helpers import limpiar_valor


class OrdenModel:
    def __init__(self):
        self.db = ConexionBD()

    def obtener_opciones_clientes(self):
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id_cliente, codigo, razon_social FROM clientes ORDER BY razon_social")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def obtener_opciones_productos(self):
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id_producto, codigo, nombre FROM productos ORDER BY nombre")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def listar_ordenes_detalle(self):
        sql = """
            SELECT op.id_orden, op.numero_orden, op.fecha_emision,
                   c.razon_social, p.nombre, op.cantidad, op.prioridad, op.estado_actual
            FROM ordenes_produccion op
            LEFT JOIN clientes c ON op.id_cliente = c.id_cliente
            INNER JOIN productos p ON op.id_producto = p.id_producto
            ORDER BY op.id_orden DESC
        """
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def guardar_orden(self, numero_orden, id_cliente, id_producto, cantidad, prioridad, estado_actual):
        sql = """
            INSERT INTO ordenes_produccion
            (numero_orden, fecha_emision, id_cliente, id_producto, cantidad, prioridad, estado_actual)
            VALUES (%s, CURDATE(), %s, %s, %s, %s, %s)
        """
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (numero_orden, id_cliente, id_producto, cantidad, prioridad, estado_actual))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def listar_crud(self):
        cols = [
            "id_orden", "numero_orden", "fecha_emision", "id_cliente",
            "id_producto", "cantidad", "especificaciones_especiales",
            "fecha_entrega_comprometida", "prioridad", "estado_actual",
        ]
        cols_sql = ", ".join(f"`{c}`" for c in cols)
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(f"SELECT {cols_sql} FROM ordenes_produccion ORDER BY id_orden ASC")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def buscar_por_id(self, id_orden):
        cols = [
            "id_orden", "numero_orden", "fecha_emision", "id_cliente",
            "id_producto", "cantidad", "especificaciones_especiales",
            "fecha_entrega_comprometida", "prioridad", "estado_actual",
        ]
        cols_sql = ", ".join(f"`{c}`" for c in cols)
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(f"SELECT {cols_sql} FROM ordenes_produccion WHERE id_orden = %s", (id_orden,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    def actualizar_orden(self, id_orden, datos):
        cols = [
            "numero_orden", "fecha_emision", "id_cliente", "id_producto",
            "cantidad", "especificaciones_especiales", "fecha_entrega_comprometida",
            "prioridad", "estado_actual",
        ]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols)
        vals = [limpiar_valor(datos.get(c)) for c in cols] + [id_orden]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(f"UPDATE ordenes_produccion SET {set_sql} WHERE id_orden = %s", vals)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar_orden(self, id_orden):
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM ordenes_produccion WHERE id_orden = %s", (id_orden,))
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()