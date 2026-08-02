# configurar_db.py
# Semana 7 - Quantum Wallet
#
# Este programa crea una base de datos SQLite llamada quantum_wallet.db.
# Se construyen dos tablas relacionadas:
#   1. usuarios
#   2. wallets
#
# Cada usuario posee una wallet mediante una llave foránea.
# Además, se insertan varios registros de prueba y se genera un reporte final.
#
# Ejecutar:
#     python configurar_db.py

import sqlite3

# =====================================================
# 1. CONEXIÓN A LA BASE DE DATOS
# =====================================================

conexion = sqlite3.connect("quantum_wallet.db")
cursor = conexion.cursor()

# Activar el uso de llaves foráneas en SQLite
cursor.execute("PRAGMA foreign_keys = ON;")


# =====================================================
# 2. CREACIÓN DE LA TABLA USUARIOS
# =====================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(

    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT,
    nit TEXT

);
""")


# =====================================================
# 3. CREACIÓN DE LA TABLA WALLETS
# =====================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS wallets(

    id_wallet INTEGER PRIMARY KEY AUTOINCREMENT,
    saldo REAL NOT NULL DEFAULT 0,
    id_propietario INTEGER,

    FOREIGN KEY(id_propietario)
        REFERENCES usuarios(id_usuario)

);
""")


# =====================================================
# 4. LIMPIAR LAS TABLAS
# =====================================================

cursor.execute("DELETE FROM wallets;")
cursor.execute("DELETE FROM usuarios;")


# =====================================================
# 5. INSERTAR USUARIOS
# =====================================================

usuarios = [

    ("Chakiba Jamal", "chakiba@quantumcore.com", None, 185000.75),

    ("Felipe Pérez", "felipe@quantumcore.com", None, 920000.50),

    ("Michael Dallas", "michael@quantumcore.com", None, 780000.00),

    ("Judith Soto", "judith@quantumcore.com", None, 265000.80),

    ("Carlos Young", "carlos@quantumcore.com", None, 1300000.40),

    ("Sasha Curtis", "sasha@quantumcore.com", None, 450500.35),

    ("Randeep Singh", "randeep@quantumcore.com", None, 2750000.90),

    ("Quantum Core S.A.S.",
     "contacto@quantumcore.com",
     "901456789-3",
     15000000.00)

]


# =====================================================
# 6. CREAR USUARIOS Y SUS WALLETS
# =====================================================

for nombre, email, nit, saldo in usuarios:

    cursor.execute(

        """
        INSERT INTO usuarios(nombre,email,nit)
        VALUES(?,?,?)
        """,

        (nombre, email, nit)

    )

    id_usuario = cursor.lastrowid

    cursor.execute(

        """
        INSERT INTO wallets(saldo,id_propietario)
        VALUES(?,?)
        """,

        (saldo, id_usuario)

    )


# =====================================================
# 7. GUARDAR CAMBIOS
# =====================================================

conexion.commit()


# =====================================================
# 8. REPORTE GENERAL
# =====================================================

print("\n")
print("=" * 60)
print("           QUANTUM WALLET")
print("        REPORTE DEL SISTEMA")
print("=" * 60)
print()

consulta = """

SELECT

u.id_usuario,
u.nombre,
w.saldo

FROM usuarios u

INNER JOIN wallets w

ON u.id_usuario = w.id_propietario

ORDER BY u.id_usuario;

"""

for id_usuario, nombre, saldo in cursor.execute(consulta):

    print(f"ID: {id_usuario}")
    print(f"Usuario : {nombre}")
    print(f"Saldo   : ${saldo:,.2f}")
    print("-" * 60)


# =====================================================
# 9. ESTADÍSTICAS DEL SISTEMA
# =====================================================

cursor.execute("SELECT COUNT(*) FROM usuarios")
total_usuarios = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM wallets")
total_wallets = cursor.fetchone()[0]

cursor.execute("SELECT SUM(saldo) FROM wallets")
saldo_total = cursor.fetchone()[0]

print()
print("=" * 60)
print("RESUMEN GENERAL")
print("=" * 60)
print(f"Usuarios registrados : {total_usuarios}")
print(f"Wallets registradas  : {total_wallets}")
print(f"Saldo total          : ${saldo_total:,.2f}")
print("=" * 60)


# =====================================================
# 10. CERRAR CONEXIÓN
# =====================================================

conexion.close()

print("\nConexión cerrada correctamente.")
