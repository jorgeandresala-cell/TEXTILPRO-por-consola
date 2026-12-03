from conexion import ConexionBD


class EmpleadoModel:
    def __init__(self):
        self.db = ConexionBD()
        self.tabla = "empleados"
        self.pk = "id_empleado"
        self.columnas = [
            "id_empleado",
            "numero_empleado",
            "nombres",
            "apellidos",
            "documento_identidad",
            "especialidad",
            "nivel_habilidad",
            "area_asignada",
            "turno_trabajo",
            "fecha_contratacion",
            "productividad_promedio",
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

    def buscar_por_id(self, id_empleado):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_empleado,))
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

    def actualizar(self, id_empleado, datos):
        cols = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [self._limpiar(datos.get(c)) for c in cols] + [id_empleado]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar(self, id_empleado):
        sql = f"DELETE FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_empleado,))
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