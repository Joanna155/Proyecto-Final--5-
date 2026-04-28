from flask import Flask, render_template, request, redirect, url_for
import pyodbc

rancho_app = Flask(__name__)

# Configuración de conexión a SQL Server
SERVER = 'DESKTOP-1IST6P7'
DATABASE = 'RanchoProgreso'
USERNAME = 'sa'   
PASSWORD = '123456Jo'

def conectar_db():
    try:
        conn = pyodbc.connect(
            f'DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={SERVER};DATABASE={DATABASE};UID={USERNAME};PWD={PASSWORD}'
        )
        return conn
    except Exception as e:
        print(f"Error de conexión: {e}")
        return None

# ==========================================
# 1. ACCESO (LOGIN)
# ==========================================
@rancho_app.route('/')
def login_page():
    return render_template('Login.html')

@rancho_app.route('/login', methods=['POST'])
def login():
    user = request.form.get('usuario')
    pasw = request.form.get('password')
    if user == 'JoannaV' and pasw == '123':
        return redirect(url_for('dashboard'))
    else:
        return "Acceso denegado. <a href='/'>Intentar de nuevo</a>"

# ==========================================
# 2. DASHBOARD UNIFICADO (CABALLOS Y TRABAJADORES)
# ==========================================
@rancho_app.route('/dashboard')
def dashboard():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        
        # 1. Traer datos de Caballos
        cursor.execute("SELECT Ejemplar, Edad, Genero, Peso_kg, Fecha_Registro, Raza, id_caballo FROM Caballos")
        datos_caballos = cursor.fetchall()
        
        # 2. Traer datos de Trabajadores
        cursor.execute("SELECT id_trabajador, Nombre, Edad, Genero, Turno, Fecha_Registro, Fecha_Registro FROM Trabajadores")
        empleados = cursor.fetchall()
        
        conexion.close()
        # Enviamos AMBAS listas al mismo HTML (dashboard1.html)
        return render_template ('dashboard1.html', Caballos=datos_caballos, Trabajadores=empleados)
    
    return "Error al conectar con la base de datos."

# ==========================================
# 3. ACCIONES DE CABALLOS
# ==========================================
@rancho_app.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form.get('nombreH')
    raza = request.form.get('razaH')
    ubicacion = request.form.get('ubicacionH') # Usando el campo del select de tu HTML
    
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        # Ajustado a las columnas que envías desde el formulario
        cursor.execute("INSERT INTO Caballos (Ejemplar, Raza, Genero) VALUES (?, ?, ?)", 
                       (nombre, raza, ubicacion))
        conexion.commit()
        conexion.close()
    return redirect(url_for('dashboard'))

@rancho_app.route ('/eliminar/<string:nombre_ejemplar>')
def eliminar(nombre_ejemplar):
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        # Eliminamos por nombre como tienes en tu enlace de la tabla
        cursor.execute("DELETE FROM Caballos WHERE Ejemplar = ?", (nombre_ejemplar,))
        conexion.commit()
        conexion.close()
    return redirect(url_for('dashboard'))

# ==========================================
# 4. ACCIONES DE TRABAJADORES
# ==========================================
@rancho_app.route('/agregar_trabajador', methods=['POST'])
def agregar_trabajador():
    nombre = request.form.get('nombreT')
    edad = request.form.get('edadT')
    genero = request.form.get('generoT')
    turno = request.form.get('turnoT')
  # nacimiento = request.form.get('nacimientoT')
    registro = request.form.get('registroT')

    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO Trabajadores (Nombre, Edad, Genero, Turno, Fecha_Registro)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (nombre, edad, genero, turno, registro,))
        conexion.commit()
        conexion.close()
    
    # Redirigimos al dashboard para ver los cambios reflejados
    return redirect(url_for('dashboard'))

# ==========================================
# ARRANQUE DEL SERVIDOR
# ==========================================
if __name__ == '__main__':
    rancho_app.run(debug=True)