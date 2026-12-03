from conexion import ConexionBD


class ProductoModel:
    def __init__(self):
        self.db = ConexionBD()
        self.tabla = "productos"
        self.pk = "id_producto"
        self.columnas = [
            "id_producto",
            "codigo",
            "nombre",
            "categoria",
            "subcategoria",
            "composicion",
            "dimensiones",
            "peso",
            "colores_disponibles",
            "procesos_fabricacion",
            "tiempo_estandar_produccion",
            "costo_objetivo",
        ]

    def obtener_todos(self):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` ORDER BY `{self.pk}` ASC"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def buscar_por_id(self, id_producto):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_producto,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    def guardar(self, datos):
        cols = [c for c in self.columnas if c != self.pk]
        cols_sql = ", ".join(f"`{c}`" for c in cols)
        placeholders = ", ".join(["%s"] * len(cols))
        sql = f"INSERT INTO `{self.tabla}` ({cols_sql}) VALUES ({placeholders})"
        valores = [self._limpiar(datos.get(c)) for c in cols]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def actualizar(self, id_producto, datos):
        cols = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [self._limpiar(datos.get(c)) for c in cols] + [id_producto]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar(self, id_producto):
        sql = f"DELETE FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_producto,))
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def _limpiar(valor):
        if valor is None:
            return None
        texto = str(valor).strip()
        return None if texto == "" else texto