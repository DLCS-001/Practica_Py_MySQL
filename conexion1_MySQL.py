import mysql.connector

conexion = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',  # Cambia por tu contraseña
    database='prueba_python',
)

cursor= conexion.cursor()
cursor.execute("SELECT * FROM usuarios")
resultados = cursor.fetchall()

print(resultados) # Imprime los resultados obtenidos de la consulta

cursor.close()
conexion.close()