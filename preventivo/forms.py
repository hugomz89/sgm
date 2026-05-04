from django import forms
from .models import Frecuencia,Preventivo,Origen,Ordenplanmp

class FrecuenciaForm(forms.ModelForm):
    class Meta:
        model = Frecuencia
        fields = ['frecuencia','observaciones']
        widgets = {
            'frecuencia': forms.Textarea(attrs={'rows': 1,'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }

class OrigenForm(forms.ModelForm):
    class Meta:
        model = Origen
        fields = '__all__'

class OrdenplanmpForm(forms.ModelForm):
    class Meta:
        model = Ordenplanmp
        fields = '__all__'



class PreventivoForm(forms.ModelForm):
    class Meta:
        model = Preventivo
        fields = '__all__'
        widgets = {
            'tarea': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

