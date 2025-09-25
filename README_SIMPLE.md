#COMPAÑERO DE VIAJE

Aplicación web simple para gestionar planes de viaje.

# Archivos Esenciales

- `travel_companion.sql` - Script SQL para crear la base de datos
- `config_mysql.py` - Configuración de MySQL
- `app.py` - Aplicación principal
- `ejecutar_app.py` - Script para ejecutar la aplicación

## 🚀 Uso Rápido

### 1. Configurar MySQL
```sql
travel_companion.sql
```

### 2. Configurar Credenciales
```python
# Edita config_mysql.py
MYSQL_USER = 'tu_usuario'
MYSQL_PASSWORD = 'tu_contraseña'
```

# 3. Ejecutar
pip install -r requirements.txt
python ejecutar_app.py

# 4. Abrir

http://localhost:5000

# Funcionalidades

- ✅ Registro e inicio de sesión
- ✅ Crear viajes con validaciones
- ✅ Unirse a viajes de otros usuarios
- ✅ Ver detalles de viajes
- ✅ Cancelar participación
- ✅ Eliminar viajes propios
