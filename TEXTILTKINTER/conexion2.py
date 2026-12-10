import mysql.connector
from mysql.connector import Error


class ConexionBD:
    def __init__(self, host="localhost", user="root", password="", database="textilpro"):
        self.config = {
            "host": host,
            "user": user,
            "password": password,
            "database": database,
        }

    def conectar(self):
        try:
            conexion = mysql.connector.connect(**self.config)
            if conexion.is_connected():
                return conexion
        except Error as e:
            raise RuntimeError(f"No se pudo conectar a MySQL ({self.config['database']}): {e}")
        return None