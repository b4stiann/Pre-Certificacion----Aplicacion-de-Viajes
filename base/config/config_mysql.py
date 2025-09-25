# =====================================================
# CONFIGURACIÓN MYSQL PARA COMPAÑERO DE VIAJE
# =====================================================
# Configuración simple para usar con el archivo travel_companion.sql

class Config:
    SECRET_KEY = 'clave-secreta-para-desarrollo-cambiar-en-produccion'
    
    # =====================================================
    # CONFIGURACIÓN DE MYSQL - CAMBIA ESTOS VALORES
    # =====================================================
    MYSQL_HOST = 'localhost'
    MYSQL_PORT = '3306'
    MYSQL_USER = 'root'          # ← Cambia por tu usuario de MySQL
    MYSQL_PASSWORD = 'root'          # ← Cambia por tu contraseña de MySQL
    MYSQL_DATABASE = 'travel_companion'
    
    # URL de conexión a MySQL
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuraciones específicas de MySQL
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 300,
        'connect_args': {
            'charset': 'utf8mb4',
            'use_unicode': True
        }
    }
