from conexion import ConexionBD


class ClienteModel:
    def __init__(self):
        self.db = ConexionBD()
        self.tabla = "clientes"
        self.pk = "id_cliente"
        self.columnas = [
            "id_cliente",
            "codigo",
            "razon_social",
            "RUC",
            "direccion_fiscal",
            "telefono",
            "correo_electronico",
            "persona_contacto",
            "limite_credito",
            "condiciones_pago",
            "categoria_volumen_compras",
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

    def buscar_por_id(self, id_cliente):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_cliente,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    def guardar(self, datos):
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            params = (
                self._limpiar(datos.get("razon_social")),
                self._limpiar(datos.get("persona_contacto")),
                self._limpiar(datos.get("direccion_fiscal")),
                self._limpiar(datos.get("codigo")),
                self._limpiar(datos.get("RUC")),
                self._limpiar(datos.get("telefono")),
                self._limpiar(datos.get("correo_electronico")),
                self._limpiar(datos.get("limite_credito")),
                self._limpiar(datos.get("condiciones_pago")),
                self._limpiar(datos.get("categoria_volumen_compras")),
            )
            cursor.callproc("InsertarCliente", params)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def actualizar(self, id_cliente, datos):
        cols_update = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols_update)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [self._limpiar(datos.get(c)) for c in cols_update] + [id_cliente]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def eliminar(self, id_cliente):
        sql = f"DELETE FROM `{self.tabla}` WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (id_cliente,))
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