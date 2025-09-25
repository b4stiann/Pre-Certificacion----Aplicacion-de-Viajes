#  COMPAÑERO DE VIAJE - INSTRUCCIONES 

# **PASOS PARA USAR LA APLICACIÓN**

# **1. Configurar MySQL**
```sql
-- Ejecutar en MySQL Workbench o línea de comandos
SOURCE travel_companion.sql;
```

# **2. Configurar Credenciales**
Editar `config_mysql.py`:
```python
MYSQL_USER = 'tu_usuario'      # ← Tu usuario de MySQL
MYSQL_PASSWORD = 'tu_password'  # ← Tu contraseña de MySQL
```

# **3. Instalar Dependencias**
```bash
# Activar entorno virtual
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

# **4. Ejecutar la Aplicación**
```bash
python ejecutar_app.py
```

# **5. Acceder a la Aplicación**
- **URL**: `http://localhost:5000`
- **Navegador**: Cualquier navegador moderno

# **FUNCIONALIDADES PRINCIPALES**

# ** Autenticación**
- **Registro**: Nombre, apellido, email, contraseña
- **Login**: Email y contraseña
- **Validaciones**: Contraseña mínima 6 caracteres, emails únicos
- **Sesiones**: Mantiene sesión activa

# ** Gestión de Viajes**
- **Crear viajes**: Destino, descripción, fechas
- **Ver viajes**: Detalles completos y participantes
- **Editar viajes**: Solo el creador puede editar
- **Eliminar viajes**: Solo el creador puede eliminar
- **Unirse a viajes**: Participar en viajes de otros
- **Cancelar participación**: Dejar un viaje

# ** Dashboard**
- **Mis viajes**: Viajes creados por el usuario
- **Viajes unidos**: Viajes en los que participa
- **Otros viajes**: Viajes disponibles para unirse
- **Acciones rápidas**: Ver, editar, eliminar, unirse

# **DISEÑO VISUAL**

# **Página de Login/Registro**
- **Panel izquierdo**: Formularios con pestañas
- **Panel derecho**: Ilustración de ciudad con gradiente
- **Colores**: Azul y turquesa (#4ecdc4, #45b7aa)
- **Tipografía**: Moderna y legible
- **Animaciones**: Transiciones suaves

# **Dashboard y Páginas**
- **Estilo limpio**: Fondos blancos, sombras sutiles
- **Navegación clara**: Enlaces y botones bien definidos
- **Responsive**: Se adapta a móviles y tablets
- **Consistencia**: Mismo estilo en todas las páginas

#  **ARCHIVOS PRINCIPALES**

```
mi_aplicacion_viajes/
├── app.py                    # Aplicación Flask principal
├── models.py                 # Modelos de base de datos
├── config_mysql.py          # Configuración MySQL
├── ejecutar_app.py          # Script de ejecución
├── travel_companion.sql     # Script de base de datos
├── requirements.txt         # Dependencias Python
└── base/
    ├── templates/           # Plantillas HTML
    │   ├── login.html       # Login/Registro moderno
    │   ├── dashboard.html   # Panel principal
    │   ├── edit_trip.html   # Editar viajes
    │   └── ...
    └── static/css/
        └── style.css        # Estilos modernos
```

**¡Disfruta planificando tus viajes con Compañero de Viaje!**
