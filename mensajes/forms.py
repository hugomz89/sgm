from mensajes.models import Mensaje
from django import forms



class MensajeForm(forms.ModelForm):
    class Meta:
        model = Mensaje
        fields = ['activo','mensaje']
        labels = {
            'activo': 'Activo',
            'mensaje': 'Mensaje',
        }
        widgets = {
            'mensaje': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }