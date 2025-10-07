from django.shortcuts import render, redirect, get_object_or_404
from .models import ServicioUñas
from .forms import ServicioUñasForm

def inicio(request):
    return render(request, 'inicio.html')

def listar_servicios(request):
    servicios = ServicioUñas.objects.all()
    return render(request, 'listar.html', {'servicios': servicios})

def crear_servicio(request):
    if request.method == 'POST':
        form = ServicioUñasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_servicios')
    else:
        form = ServicioUñasForm()
    return render(request, 'crear.html', {'form': form})

def eliminar_servicio(request, pk):
    servicio = get_object_or_404(ServicioUñas, pk=pk)
    if request.method == 'POST':
        servicio.delete()
        return redirect('listar_servicios')
    return render(request, 'eliminar.html', {'servicio': servicio})
