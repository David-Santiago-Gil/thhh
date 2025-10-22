import random
import time
import psycopg2
from datetime import datetime

# --- Datos del sistema IoT agrícola ---
cultivos_disponibles = ["maíz", "trigo", "soya"]
cultivo_actual = "maíz"

sensores = {
    "humedad": 0,
    "temperatura": 0,
    "luz": 0
}

# --- Conexión a PostgreSQL ---
def conectar_bd():
    try:
        conn = psycopg2.connect(
            host="localhost",
            user="postgres",
            password="1234",
            database="cultivos_auto",
            port="5432"
        )
        return conn
    except Exception as e:
        print("❌ Error al conectar con la base de datos:", e)
        return None

# --- Funciones del sistema ---
def mostrar_menu():
    print("\n--- Plataforma de Gestión de Cosechas Automatizada ---")
    print("1. Leer sensores (IoT)")
    print("2. Guardar datos en la base de datos")
    print("3. Generar informe de cosecha")
    print("4. Cambiar cultivo")
    print("5. Salir")
    print("------------------------------------------------------")

def leer_sensores():
    sensores["humedad"] = random.randint(30, 90)
    sensores["temperatura"] = random.randint(15, 35)
    sensores["luz"] = random.randint(200, 800)
    print("\n--- Datos de sensores IoT ---")
    for s, v in sensores.items():
        print(f"{s.capitalize()}: {v}")
    print("------------------------------")

def guardar_datos():
    conn = conectar_bd()
    if conn is None:
        return
    
    cursor = conn.cursor()
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tipo = cultivo_actual
    cantidad = random.randint(1, 30)  # Simula hectáreas cosechadas
    temporada = random.choice(["lluvia", "seca"])  # Simula temporada
    
    try:
        cursor.execute(
            "INSERT INTO cult (fecha, tipo, cantidad, temporada, humedad, temperatura, luz) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (fecha, tipo, cantidad, temporada, sensores["humedad"], sensores["temperatura"], sensores["luz"])
        )
        conn.commit()
        print(f"✅ Datos guardados correctamente para {tipo.capitalize()} ({fecha})")
    except Exception as e:
        print("❌ Error al guardar los datos:", e)
    finally:
        cursor.close()
        conn.close()

def generar_informe():
    print("\n--- Informe de la Cosecha ---")
    print(f"Cultivo: {cultivo_actual.capitalize()}")
    print(f"Humedad: {sensores['humedad']}%")
    print(f"Temperatura: {sensores['temperatura']}°C")
    print(f"Luz: {sensores['luz']} lux")
    
    if sensores["humedad"] < 40:
        estado = "Riesgo de sequía"
    elif sensores["humedad"] > 80:
        estado = "Exceso de humedad"
    else:
        estado = "Condiciones óptimas"
    
    print(f"Estado general: {estado}")
    print("------------------------------------------------------")

def cambiar_cultivo():
    global cultivo_actual
    print("\nCultivos disponibles:")
    for c in cultivos_disponibles:
        print("-", c.capitalize())
    nuevo = input("Escribe el cultivo que deseas monitorear: ").lower().strip()
    if nuevo in cultivos_disponibles:
        cultivo_actual = nuevo
        print(f"✅ Cultivo cambiado a {cultivo_actual.capitalize()}")
    else:
        print("❌ Cultivo no compatible con el sistema IoT.")

# --- Programa principal ---
def iniciar_plataforma():
    print("Bienvenido a la Plataforma de Gestión de Cosechas Automatizada 🌾")
    print("Integrada con ERP Agrícola, sensores IoT y base de datos PostgreSQL.")
    
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == '1':
            leer_sensores()
        elif opcion == '2':
            guardar_datos()
        elif opcion == '3':
            generar_informe()
        elif opcion == '4':
            cambiar_cultivo()
        elif opcion == '5':
            print("Saliendo del sistema... 🌱")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")

# --- Inicio del sistema ---
if __name__ == "__main__":
    iniciar_plataforma()
