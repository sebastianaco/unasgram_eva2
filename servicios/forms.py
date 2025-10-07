from django import forms
from .models import ServicioUñas

class ServicioUñasForm(forms.ModelForm):
    class Meta:
        model = ServicioUñas
        fields = ['nombre', 'descripcion', 'precio']
