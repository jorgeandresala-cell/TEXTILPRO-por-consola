from conexion import ConexionBD


class AsignacionProduccionModel:
    def __init__(self):
        self.db = ConexionBD()
        self.tabla = "asignaciones_produccion"
        self.pk = "id_asignacion"
        self.columnas = [
            "id_asignacion",
            "id_orden",
            "id_maquina",
            "codigo_lote",
            "cantidad_asignada",
            "cantidad_producida",
            "metros_consumidos",
            "tiempo_real_horas",
            "fecha_inicio",
            "fecha_fin",
            "estado_asignacion",
            "observaciones",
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

    def buscar_por_id(self, id_asignacion):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_asignacion,))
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

    def actualizar(self, id_asignacion, datos):
        cols = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [self._limpiar(datos.get(c)) for c in cols] + [id_asignacion]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar(self, id_asignacion):
        sql = f"DELETE FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_asignacion,))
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