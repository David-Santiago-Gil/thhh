import psycopg2

# Pedimos los datos al usuario
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
cedula = input("Ingrese su cédula: ")

# Conexión a la base de datos 'cultivos_auto'
conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="1234",   # tu contraseña real
    database="cultivos_auto",
    port="5432"
)
print("✅ Conexión exitosa a la base de datos")
