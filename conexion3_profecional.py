import mysql.connector
from mysql.connector import Error

conexion = None
try:
    conexion = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='prueba_python')
    if conexion.is_connected():
        print("Conexión exitosa a MySQL")
        cursor = conexion.cursor()
        cursor.execute("SELECT DATABASE();")
        db_actual = cursor.fetchone()
        print(f"Base de datos actual: {db_actual[0]}")

except Error as e:
    print(f"Error al conectar a MySQL: {e}")

finally:
    if conexion is not None and conexion.is_connected():
        cursor.close()
        conexion.close()
        print("Conexión cerrada")