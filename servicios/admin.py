from django.contrib import admin
from .models import ServicioUñas

# Creamos una clase para personalizar cómo se muestra el modelo en el admin
class ServicioUñasAdmin(admin.ModelAdmin):
    # Campos que se mostrarán en la lista
    list_display = ['nombre', 'precio', 'duracion', 'descripcion']
    # Campos por los que se puede buscar
    search_fields = ['nombre', 'descripcion']
    # Campos por los que se puede filtrar
    list_filter = ['precio', 'duracion']
    # Ordenar por nombre por defecto
    ordering = ['nombre']

# Registramos el modelo con su configuración personalizada
admin.site.register(ServicioUñas, ServicioUñasAdmin)