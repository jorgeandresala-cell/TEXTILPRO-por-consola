from conexion import ConexionBD


class MateriaPrimaModel:
    def __init__(self):
        self.db = ConexionBD()
        self.tabla = "materias_primas"
        self.pk = "id_materia"
        self.columnas = [
            "id_materia",
            "codigo",
            "descripcion",
            "tipo",
            "unidad_medida",
            "caracteristicas_tecnicas",
            "proveedor_principal",
            "pais_origen",
            "precio_unitario",
            "stock_minimo",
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

    def buscar_por_id(self, id_materia):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_materia,))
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

    def actualizar(self, id_materia, datos):
        cols = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [self._limpiar(datos.get(c)) for c in cols] + [id_materia]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar(self, id_materia):
        sql = f"DELETE FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_materia,))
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