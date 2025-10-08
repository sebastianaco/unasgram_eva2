# Importa el objeto 'admin' para poder registrar las URLs del panel de administración de Django.
from django.contrib import admin
# Importa las funciones 'path' para definir patrones de URL e 'include' para delegar el enrutamiento a otras aplicaciones.
from django.urls import path, include

# 'urlpatterns' es una lista que Django recorre en orden para encontrar una coincidencia con la URL solicitada.
urlpatterns = [
    # Define la ruta para el panel de administración de Django.
    # Cualquier URL que comience con 'admin/' será manejada por el sitio de administración de Django.
    path('admin/', admin.site.urls),
    
    # Define la ruta principal de la aplicación.
    # El patrón '' (una cadena vacía) coincide con la URL raíz del sitio (ej: http://127.0.0.1:8000/).
    # 'include('servicios.urls')' le dice a Django que cualquier URL que coincida hasta este punto
    # debe ser manejada por el archivo 'urls.py' de la aplicación 'servicios'.
    path('', include('servicios.urls')),
]