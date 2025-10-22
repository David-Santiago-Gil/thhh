import random
import time

# --- Datos del sistema IoT agrícola ---
cultivos_disponibles = ["maíz", "trigo", "soya"]
cultivo_actual = "maíz"

sensores = {
    "humedad": 0,
    "temperatura": 0,
    "luz": 0
}

# --- Roles de usuario ---
roles = {
    "admin": "Configura el sistema y revisa integraciones ERP.",
    "agricultor": "Monitorea la cosecha y recibe alertas."
}

# --- Funciones del sistema ---
def mostrar_menu():
    print("\n--- Plataforma de Gestión de Cosechas Automatizada ---")
    print("1. Ver estado de sensores (IoT)")
    print("2. Generar informe de cosecha")
    print("3. Cambiar cultivo")
    print("4. Ver perfil del usuario")
    print("5. Salir del sistema")
    print("------------------------------------------------------")

def leer_sensores():
    sensores["humedad"] = random.randint(30, 90)
    sensores["temperatura"] = random.randint(15, 35)
    sensores["luz"] = random.randint(200, 800)
    print("\n--- Datos de sensores IoT ---")
    for s, v in sensores.items():
        print(f"{s.capitalize()}: {v}")
    print("------------------------------")

def generar_informe():
    print("\nGenerando informe automático...")
    time.sleep(1.5)
    print(f"\n--- Informe de la Cosecha ({cultivo_actual.capitalize()}) ---")
    print(f"Humedad: {sensores['humedad']}%")
    print(f"Temperatura: {sensores['temperatura']}°C")
    print(f"Luz: {sensores['luz']} lux")
    
    # Evaluación simple del estado del cultivo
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

def ver_perfil():
    print("\n--- Roles del sistema ---")
    for nombre, desc in roles.items():
        print(f"{nombre.capitalize()}: {desc}")
    print("--------------------------")

# --- Función principal ---
def iniciar_plataforma():
    print("Bienvenido a la Plataforma de Gestión de Cosechas Automatizada 🌾")
    print("Integrada con ERP Agrícola y sensores IoT.")
    
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == '1':
            leer_sensores()
        elif opcion == '2':
            generar_informe()
        elif opcion == '3':
            cambiar_cultivo()
        elif opcion == '4':
            ver_perfil()
        elif opcion == '5':
            print("Saliendo del sistema... 🌱")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")

# --- Inicio del sistema ---
if __name__ == "__main__":
    iniciar_plataforma()