# Importamos TestCase para crear nuestras pruebas
from django.test import TestCase
# Importamos reverse para generar URLs
from django.urls import reverse
# Importamos el modelo que vamos a probar
from .models import ServicioUñas

class ServicioUñasTests(TestCase):
    """Clase para pruebas del modelo ServicioUñas y sus vistas"""

    def setUp(self):
        """
        Configura datos de prueba antes de cada test.
        Crea un servicio de ejemplo para usar en las pruebas.
        """
        # Creamos un servicio de prueba
        self.servicio = ServicioUñas.objects.create(
            nombre="Manicura Básica",
            descripcion="Servicio básico de manicura",
            precio=15000,
            duracion=30
        )

    def test_creacion_servicio(self):
        """Prueba la creación correcta de un servicio"""
        # Verificamos que los datos se guardaron correctamente
        self.assertEqual(self.servicio.nombre, "Manicura Básica")
        self.assertEqual(self.servicio.precio, 15000)
        self.assertEqual(self.servicio.duracion, 30)

    def test_str_representation(self):
        """Prueba la representación en string del modelo"""
        # Verificamos que el método __str__ funcione correctamente
        self.assertEqual(str(self.servicio), "Manicura Básica")

    def test_lista_servicios_view(self):
        """Prueba que la vista de listar servicios funcione"""
        # Hacemos una petición GET a la vista
        response = self.client.get(reverse('servicios:listar_servicios'))
        # Verificamos que la respuesta sea exitosa
        self.assertEqual(response.status_code, 200)
        # Verificamos que use el template correcto
        self.assertTemplateUsed(response, 'listar_servicios.html')

    def test_crear_servicio_view(self):
        """Prueba la creación de un servicio a través de la vista"""
        # Datos para crear un nuevo servicio
        datos = {
            'nombre': 'Pedicura Spa',
            'descripcion': 'Tratamiento completo',
            'precio': 25000,
            'duracion': 60
        }
        # Hacemos una petición POST a la vista
        response = self.client.post(reverse('servicios:crear_servicio'), datos)
        # Verificamos que redirija después de crear
        self.assertEqual(response.status_code, 302)
        # Verificamos que el servicio se creó en la base de datos
        self.assertTrue(ServicioUñas.objects.filter(nombre='Pedicura Spa').exists())

    def test_detalle_servicio_view(self):
        """Prueba que la vista de detalle de un servicio funcione"""
        # Generamos la URL para el detalle del servicio creado en setUp
        url = reverse('servicios:detalle_servicio', args=[self.servicio.pk])
        response = self.client.get(url)
        # Verificamos que la respuesta sea exitosa
        self.assertEqual(response.status_code, 200)
        # Verificamos que se esté usando el template correcto
        self.assertTemplateUsed(response, 'detalle.html')
        # Verificamos que el contenido del servicio esté en la respuesta
        self.assertContains(response, "Manicura Básica")

    def test_editar_servicio_view(self):
        """Prueba la edición de un servicio a través de la vista"""
        url = reverse('servicios:editar_servicio', args=[self.servicio.pk])
        # Nuevos datos para actualizar el servicio
        datos_actualizados = {
            'nombre': 'Manicura Premium',
            'descripcion': 'Servicio premium de manicura con exfoliación',
            'precio': 20000,
            'duracion': 45
        }
        response = self.client.post(url, datos_actualizados)
        # Verificamos que redirija a la lista de servicios
        self.assertEqual(response.status_code, 302)
        # Refrescamos el objeto desde la base de datos para obtener los datos actualizados
        self.servicio.refresh_from_db()
        # Verificamos que el nombre se haya actualizado
        self.assertEqual(self.servicio.nombre, 'Manicura Premium')

    def test_eliminar_servicio_view(self):
        """Prueba la eliminación de un servicio a través de la vista"""
        url = reverse('servicios:eliminar_servicio', args=[self.servicio.pk])
        response = self.client.post(url)
        # Verificamos que redirija a la lista de servicios
        self.assertEqual(response.status_code, 302)
        # Verificamos que el servicio ya no exista en la base de datos
        self.assertFalse(ServicioUñas.objects.filter(pk=self.servicio.pk).exists())