from conexion import Conn

Cursor = Conn.cursor()

# Crear tabla
Cursor.execute("""
CREATE TABLE IF NOT EXISTS Curso (
    Id SERIAL PRIMARY KEY,
    Nombre VARCHAR(50) NOT NULL,
    Codigo VARCHAR(10) NOT NULL,
    Salon INT NOT NULL
)
""")

Conn.commit()
Cursor.close()
Conn.close()

print("✅ Tabla 'Curso' creada correctamente.")
