# Importa la función 'path' para definir patrones de URL y el módulo 'views' de la misma aplicación.
from django.urls import path
from . import views

# Define un "espacio de nombres" (namespace) para esta aplicación.
# Permite evitar colisiones de nombres de URL con otras apps y referirse a ellas como 'servicios:nombre_url'.
app_name = 'servicios'

# 'urlpatterns' es una lista de patrones de URL que Django buscará.
urlpatterns = [
    # URL raíz de la app ('/'). Llama a la vista 'inicio' y se le da el nombre 'inicio'.
    path('', views.inicio, name='inicio'),
    # URL '/servicios/'. Llama a la vista 'listar_servicios'.
    path('servicios/', views.listar_servicios, name='listar_servicios'),
    # URL '/crear/'. Llama a la vista 'crear_servicio'.
    path('crear/', views.crear_servicio, name='crear_servicio'),
    # URL para eliminar, ej: '/eliminar/5/'. '<int:pk>' captura un entero de la URL y lo pasa como argumento 'pk' a la vista.
    path('eliminar/<int:pk>/', views.eliminar_servicio, name='eliminar_servicio'),
    # URL para ver detalles, ej: '/detalle/5/'.
    path('detalle/<int:pk>/', views.detalle_servicio, name='detalle_servicio'),
    # URL para editar, ej: '/editar/5/'.
    path('editar/<int:pk>/', views.editar_servicio, name='editar_servicio'),
    # URL '/buscar/'. Llama a la vista 'buscar_servicios'.
    path('buscar/', views.buscar_servicios, name='buscar_servicios'),
]