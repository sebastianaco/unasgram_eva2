# Importa el módulo 'models' de Django, que contiene las herramientas para definir la estructura de la base de datos.
from django.db import models

# Define el modelo 'ServicioUñas', que se traducirá en una tabla en la base de datos.
class ServicioUñas(models.Model):
    # Campo de texto para el nombre del servicio, con un máximo de 100 caracteres.
    nombre = models.CharField(max_length=100)
    # Campo de texto largo para la descripción, sin límite de caracteres.
    descripcion = models.TextField()
    # Campo para números decimales, ideal para precios. 'max_digits' es el total de dígitos y 'decimal_places' son los decimales.
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    # Campo para números enteros. 'help_text' muestra una ayuda en el panel de administración.
    duracion = models.IntegerField(help_text="Duración en minutos")
    # Campo de fecha y hora que guarda automáticamente la fecha y hora de creación del registro. No se puede modificar después.
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    # Método especial que define cómo se representará un objeto de esta clase como una cadena de texto.
    # Es muy útil en el panel de administración de Django para ver nombres legibles en lugar de "Objeto (1)".
    def __str__(self):
        return self.nombre

    # La clase 'Meta' permite configurar opciones adicionales para el modelo.
    class Meta:
        # Nombre legible para un solo objeto del modelo, usado en el admin.
        verbose_name = "Servicio de Uñas"
        # Nombre legible para múltiples objetos del modelo (el plural), usado en el admin.
        verbose_name_plural = "Servicios de Uñas"