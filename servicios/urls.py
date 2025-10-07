from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('listar/', views.listar_servicios, name='listar_servicios'),
    path('crear/', views.crear_servicio, name='crear_servicio'),
    path('eliminar/<int:pk>/', views.eliminar_servicio, name='eliminar_servicio'),
]
