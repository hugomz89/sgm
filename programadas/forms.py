from .models import Ordenprog,OrdenParcial
from django import forms



class OrdenprogForm(forms.ModelForm):
    class Meta:
        model = Ordenprog
        fields = '__all__'
        widgets={
            'activo': forms.Select(attrs={'class': 'form-control'}),
            'origen': forms.Select(attrs={'class': 'form-control'}),
            'tarea': forms.Textarea(attrs={'rows':2,'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows':2,'class': 'form-control'}),
            'tiempo': forms.NumberInput(attrs={'class': 'form-control'}),
            'fecha': forms.NumberInput(attrs={'class': 'form-control'}),
            'frecuencia': forms.Select(attrs={'class': 'form-control'}),
            'responsable': forms.Select(attrs={'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
        }


class OrdenParcialForm(forms.ModelForm):
    class Meta:
        model = OrdenParcial
        fields = '__all__'
        widgets={
            'idordenprog': forms.Select(attrs={'class': 'form-control'}),
            'registro': forms.Select(attrs={'class': 'form-control'}),
            'fecha_inicio': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                },
                format='%Y-%m-%dT%H:%M'
            ),
            'fecha_fin': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                },
                format='%Y-%m-%dT%H:%M'
            ),
        }

