# Importa funciones de atajo de Django: 'render' para mostrar plantillas, 'redirect' para redirigir a otra URL,
# y 'get_object_or_404' para obtener un objeto o devolver un error 404 si no existe.
from django.shortcuts import render, redirect, get_object_or_404
# Importamos el modelo ServicioUñas que usaremos
from .models import ServicioUñas  
# Importa el objeto 'Q' para construir consultas complejas a la base de datos con operadores lógicos (OR, AND).
from django.db.models import Q
# Importamos el formulario que creamos para ServicioUñas
from .forms import ServicioUñasForm


# Vista que renderiza la página de inicio.
def inicio(request):
    # 'render' toma la petición, el nombre de la plantilla y un diccionario de contexto (opcional).
    return render(request, 'inicio.html')

# Vista que obtiene y muestra todos los servicios.
def listar_servicios(request):
    # Obtiene todos los objetos del modelo 'ServicioUñas' de la base de datos.
    servicios = ServicioUñas.objects.all()
    # Renderiza la plantilla 'listar_servicios.html', pasándole la lista de servicios en el contexto.
    return render(request, 'listar_servicios.html', {
        'servicios': servicios
    })

# Vista para crear un nuevo servicio. Maneja tanto la muestra del formulario (GET) como su envío (POST).
def crear_servicio(request):
    # Comprueba si la petición es de tipo POST (el usuario ha enviado el formulario).
    if request.method == 'POST':
        # Crea una instancia del formulario y la rellena con los datos enviados en la petición (request.POST).
        form = ServicioUñasForm(request.POST)
        # Comprueba si los datos del formulario son válidos (según las reglas del formulario y del modelo).
        if form.is_valid():
            # Si es válido, guarda el nuevo objeto en la base de datos.
            form.save()
            # Redirige al usuario a la URL con el nombre 'listar_servicios' dentro del namespace 'servicios'.
            return redirect('servicios:listar_servicios')
    else:
        # Si la petición es GET (el usuario acaba de entrar a la página), crea una instancia de un formulario vacío.
        form = ServicioUñasForm()
    # Renderiza la plantilla 'crear.html' y le pasa el formulario (vacío o con errores) en el contexto.
    return render(request, 'crear.html', {'form': form})

# Vista para eliminar un servicio. 'pk' es la clave primaria del servicio a eliminar.
def eliminar_servicio(request, pk):
    # Obtiene el servicio con la clave primaria (pk) especificada. Si no lo encuentra, muestra una página de error 404.
    servicio = get_object_or_404(ServicioUñas, pk=pk)
    # Si el usuario confirma la eliminación (enviando el formulario POST)...
    if request.method == 'POST':
        # ...elimina el objeto de la base de datos.
        servicio.delete()
        # Redirige a la lista de servicios.
        return redirect('servicios:listar_servicios')
    # Si es una petición GET, muestra la página de confirmación de eliminación.
    return render(request, 'eliminar.html', {'servicio': servicio})


# Vista para mostrar los detalles de un único servicio.
def detalle_servicio(request, pk):
    """
    Vista para mostrar los detalles de un servicio específico
    """
    # Obtiene el servicio por su 'pk' o devuelve un 404.
    servicio = get_object_or_404(ServicioUñas, pk=pk)
    # Renderiza la plantilla de detalle, pasándole el objeto 'servicio'.
    return render(request, 'detalle.html', {'servicio': servicio})


# Vista para editar un servicio existente.
def editar_servicio(request, pk):
    """
    Vista para editar un servicio existente
    """
    # Obtiene el servicio a editar o devuelve un 404.
    servicio = get_object_or_404(ServicioUñas, pk=pk)
    
    # Si el usuario envía el formulario de edición...
    if request.method == 'POST':
        # ...crea una instancia del formulario con los datos enviados (request.POST) y la asocia al objeto existente ('instance=servicio').
        form = ServicioUñasForm(request.POST, instance=servicio)
        # Valida los datos.
        if form.is_valid():
            # Guarda los cambios en el objeto existente en la base de datos.
            form.save()
            # Redirige a la lista de servicios.
            return redirect('servicios:listar_servicios')
    else:
        # Si es una petición GET, crea el formulario y lo rellena con los datos del objeto 'servicio' existente.
        form = ServicioUñasForm(instance=servicio)
    
    # Renderiza la plantilla de edición, pasándole el formulario y el objeto servicio.
    return render(request, 'editar.html', {
        'form': form,
        'servicio': servicio
    })
    
# Vista para buscar servicios.
def buscar_servicios(request):
    """
    Vista para buscar servicios por nombre o descripción
    """
    # Obtiene el valor del parámetro 'q' de la URL (ej: /buscar/?q=manicura). Si no existe, devuelve una cadena vacía.
    query = request.GET.get('q', '')
    # Si hay un término de búsqueda...
    if query:
        # ...filtra los servicios. 'Q' permite hacer una consulta OR.
        # '__icontains' busca un texto sin distinguir mayúsculas/minúsculas.
        servicios = ServicioUñas.objects.filter(
            Q(nombre__icontains=query) |
            Q(descripcion__icontains=query)
        )
    else:
        # Si no hay término de búsqueda, muestra todos los servicios.
        servicios = ServicioUñas.objects.all()
    
    # Renderiza la plantilla de búsqueda, pasándole los resultados y el término de búsqueda.
    return render(request, 'buscar.html', {
        'servicios': servicios,
        'query': query
    })