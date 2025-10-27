from Conexion import Conn

cursor = Conn.cursor()
cursor.execute("SELECT * FROM personas ORDER BY id")
registros = cursor.fetchall()

if len(registros) == 0:
    print("No hay registros")
else:
    print(f"Se encontraron {len(registros)} registros")
    for registro in registros:
        print(f"ID: {registro[0]}")
        print(f"Nombre: {registro[1]}")

cursor.close()
Conn.close()