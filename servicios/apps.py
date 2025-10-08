from django.apps import AppConfig


class ServiciosConfig(AppConfig):
    """
    Configuración de la aplicación Servicios.
    Esta app maneja los servicios de uñas ofrecidos.
    """
    # Configuración del campo automático para la base de datos
    default_auto_field = 'django.db.models.BigAutoField'
    
    # Nombre de la aplicación
    name = 'servicios'
    
    # Nombre visible en el admin
    verbose_name = 'Gestión de Servicios de Uñas'

    def ready(self):
        """
        Método que se ejecuta cuando la aplicación está lista.
        Aquí puedes incluir:
        - Importación de signals
        - Configuración inicial
        - Carga de datos por defecto
        """
        try:
            import servicios.signals  # Importar signals si los tienes
        except ImportError:
            pass