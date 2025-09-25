#!/usr/bin/env python3
"""
Script simple para ejecutar la aplicación Compañero de Viaje
"""

import os
import sys

def verificar_dependencias():
    """Verificar que las dependencias estén instaladas"""
    try:
        import flask
        import pymysql
        from flask_sqlalchemy import SQLAlchemy
        print("✅ Todas las dependencias están instaladas")
        return True
    except ImportError as e:
        print(f"❌ Faltan dependencias: {e}")
        print("Ejecuta: pip install -r requirements.txt")
        return False

def verificar_configuracion():
    """Verificar la configuración de MySQL"""
    try:
        from base.config.config_mysql import Config
        print(f"✅ Configuración cargada:")
        print(f"   - Host: {Config.MYSQL_HOST}")
        print(f"   - Puerto: {Config.MYSQL_PORT}")
        print(f"   - Usuario: {Config.MYSQL_USER}")
        print(f"   - Base de datos: {Config.MYSQL_DATABASE}")
        return True
    except Exception as e:
        print(f"❌ Error en configuración: {e}")
        return False

def main():
    print("🚀 COMPAÑERO DE VIAJE - VERIFICACIÓN Y EJECUCIÓN")
    print("=" * 50)
    
    # Verificar dependencias
    if not verificar_dependencias():
        sys.exit(1)
    
    # Verificar configuración
    if not verificar_configuracion():
        print("\n💡 Asegúrate de:")
        print("1. Haber ejecutado el archivo travel_companion.sql en MySQL")
        print("2. Configurar correctamente config_mysql.py")
        sys.exit(1)
    
    print("\n🎉 ¡Todo listo! Iniciando la aplicación...")
    print("📱 Abre tu navegador en: http://localhost:5000")
    print("⏹️  Presiona Ctrl+C para detener la aplicación")
    print("=" * 50)
    
    # Ejecutar la aplicación
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        print(f"❌ Error al ejecutar la aplicación: {e}")
        print("\n💡 Posibles soluciones:")
        print("1. Verifica que MySQL esté ejecutándose")
        print("2. Revisa las credenciales en config_mysql.py")
        print("3. Asegúrate de que la base de datos 'travel_companion' existe")

if __name__ == "__main__":
    main()
