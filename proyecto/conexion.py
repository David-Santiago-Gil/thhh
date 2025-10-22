import psycopg2  # o psycopg dependiendo de tu versión

# Conexión
Conn = psycopg2.connect(
    host="localhost",
    database="cultivos_auto",
    user="postgres",
    password="1234"
)

print (Conn)

print("✅ Conexión exitosa a la base de datos")