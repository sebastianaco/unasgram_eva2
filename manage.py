#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from pathlib import Path

def check_environment():
    """Verifica la configuración del entorno"""
    # Verificar Python versión
    if sys.version_info < (3, 8):
        raise RuntimeError("Este proyecto requiere Python 3.8+")
    
    # Verificar entorno virtual
    if not hasattr(sys, 'real_prefix') and not hasattr(sys, 'base_prefix'):
        print("WARNING: No se detectó un entorno virtual activo")

def main():
    """Run administrative tasks."""
    # Verificar entorno
    check_environment()
    
    # Configurar settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'unasgram_eva2.settings')
    
    # Verificar directorio del proyecto
    BASE_DIR = Path(__file__).resolve().parent
    if not (BASE_DIR / 'unasgram_eva2' / 'settings.py').exists():
        raise RuntimeError(
            "No se encontró el archivo settings.py. "
            "Verifique la estructura del proyecto."
        )
    
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    # Agregar verificación de argumentos
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("Iniciando servidor de desarrollo...")
        print(f"Directorio base: {BASE_DIR}")
        
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()