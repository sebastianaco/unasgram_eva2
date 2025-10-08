# Importamos el módulo forms de Django para crear formularios
from django import forms
# Importamos el modelo ServicioUñas que usaremos en el formulario
from .models import ServicioUñas

# Definimos el formulario como una clase que hereda de 'forms.ModelForm'.
# 'ModelForm' crea automáticamente campos de formulario a partir de un modelo de Django.
class ServicioUñasForm(forms.ModelForm):
    # Personalizamos el campo 'nombre'. Aunque ModelForm lo crea, aquí lo redefinimos para añadir atributos HTML.
    nombre = forms.CharField(
        # 'widget' define cómo se renderizará el campo en HTML. 'TextInput' es un <input type="text">.
        widget=forms.TextInput(attrs={
            'class': 'form-control', # Añade una clase CSS de Bootstrap para estilizarlo.
            'placeholder': 'Ingrese nombre del servicio' # Texto de ejemplo que aparece en el campo vacío.
        })
    )
    
    # Personalizamos el campo 'descripcion'.
    descripcion = forms.CharField(
        # Usamos 'Textarea' para un campo de texto de múltiples líneas (<textarea>).
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4, # Define la altura inicial del campo en 4 filas.
            'placeholder': 'Describa el servicio'
        })
    )
    
    # Personalizamos el campo 'precio'.
    precio = forms.DecimalField(
        # Usamos 'NumberInput' para un campo de tipo número (<input type="number">).
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '$' # Texto de ejemplo.
        }),
        min_value=0 # Validación a nivel de formulario para no permitir precios negativos.
    )

    # Personalizamos el campo 'duracion'.
    duracion = forms.IntegerField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Duración en minutos'
        }),
        min_value=1, # La duración debe ser de al menos 1 minuto.
        label="Duración (minutos)" # Etiqueta que se mostrará junto al campo en el HTML.
    )

    # La clase 'Meta' interna es obligatoria en un ModelForm. Sirve para conectar el formulario con el modelo.
    class Meta:
        model = ServicioUñas  # Indica que este formulario trabajará con el modelo 'ServicioUñas'.
        # 'fields' es una lista de los campos del modelo que se incluirán en el formulario.
        fields = ['nombre', 'descripcion', 'precio', 'duracion']
        
    # Método de validación personalizado para un campo específico. El formato es 'clean_<nombre_del_campo>'.
    def clean_precio(self):
        # Obtiene el valor del campo 'precio' ya procesado por Django.
        precio = self.cleaned_data.get('precio')
        # Si el precio es menor o igual a cero...
        if precio <= 0:
            # ...lanza una 'ValidationError'. Este mensaje se mostrará al usuario junto al campo de precio.
            raise forms.ValidationError('El precio debe ser mayor a 0')
        # Si la validación pasa, siempre se debe devolver el valor limpio.
        return precio