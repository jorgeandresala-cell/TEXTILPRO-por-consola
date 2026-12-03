from conexion import ConexionBD


class ModeloCRUD:
    def __init__(self, tabla, columnas, pk):
        self.db = ConexionBD()
        self.tabla = tabla
        self.columnas = columnas
        self.pk = pk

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

    def buscar_por_pk(self, valor_pk):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (valor_pk,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    def insertar(self, datos_dict):
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            if self.tabla == "clientes":
                params = (
                    datos_dict.get("razon_social"),
                    datos_dict.get("persona_contacto"),
                    datos_dict.get("direccion_fiscal"),
                    datos_dict.get("codigo"),
                    datos_dict.get("RUC"),
                    datos_dict.get("telefono"),
                    datos_dict.get("correo_electronico"),
                    self._to_none_if_empty(datos_dict.get("limite_credito")),
                    datos_dict.get("condiciones_pago"),
                    datos_dict.get("categoria_volumen_compras"),
                )
                cursor.callproc("InsertarCliente", params)
            else:
                cols_insert = []
                vals_insert = []
                for col in self.columnas:
                    val = self._to_none_if_empty(datos_dict.get(col))
                    if col == self.pk and val is None:
                        continue
                    cols_insert.append(f"`{col}`")
                    vals_insert.append(val)

                cols_sql = ", ".join(cols_insert)
                placeholders = ", ".join(["%s"] * len(vals_insert))
                sql = f"INSERT INTO `{self.tabla}` ({cols_sql}) VALUES ({placeholders})"
                cursor.execute(sql, vals_insert)

            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def actualizar(self, valor_pk, datos_dict):
        cols_update = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols_update)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [self._to_none_if_empty(datos_dict.get(c)) for c in cols_update] + [valor_pk]

        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar(self, valor_pk):
        sql = f"DELETE FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (valor_pk,))
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def _to_none_if_empty(valor):
        if valor is None:
            return None
        texto = str(valor).strip()
        return None if texto == "" else texto