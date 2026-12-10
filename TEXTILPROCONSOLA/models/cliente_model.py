from conexion import ConexionBD
from utils.helpers import limpiar_valor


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
            "ruta_logo",
        ]

    def listar(self):
        cols_sql = ", ".join(f"`{c}`" for c in self.columnas)
        sql = f"SELECT {cols_sql} FROM `{self.tabla}` ORDER BY `{self.pk}` DESC"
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
                limpiar_valor(datos.get("razon_social")),
                limpiar_valor(datos.get("persona_contacto")),
                limpiar_valor(datos.get("direccion_fiscal")),
                limpiar_valor(datos.get("codigo")),
                limpiar_valor(datos.get("RUC")),
                limpiar_valor(datos.get("telefono")),
                limpiar_valor(datos.get("correo_electronico")),
                limpiar_valor(datos.get("limite_credito")),
                limpiar_valor(datos.get("condiciones_pago")),
                limpiar_valor(datos.get("categoria_volumen_compras")),
            )
            cursor.callproc("InsertarCliente", params)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def actualizar(self, id_cliente, datos):
        cols_upd = [c for c in self.columnas if c != self.pk]
        set_sql = ", ".join(f"`{c}` = %s" for c in cols_upd)
        sql = f"UPDATE `{self.tabla}` SET {set_sql} WHERE `{self.pk}` = %s"
        valores = [limpiar_valor(datos.get(c)) for c in cols_upd] + [id_cliente]
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, valores)
            conn.commit()
            return cursor.rowcount
        finally:
            cursor.close()
            conn.close()

    def actualizar_imagen(self, id_cliente, ruta_relativa):
        sql = f"UPDATE `{self.tabla}` SET `ruta_logo` = %s WHERE `{self.pk}` = %s"
        conn = self.db.conectar()
        try:
            cursor = conn.cursor()
            cursor.execute(sql, (str(ruta_relativa) if ruta_relativa else None, id_cliente))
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