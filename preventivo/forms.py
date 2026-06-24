from django import forms
from .models import Frecuencia,Preventivo,Origen,Ordenplanmp,RepuestosPlanMp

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
            'activo': forms.Select(attrs={'class': 'form-control'}),
            'tarea': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
            'tipomant': forms.Select(attrs={'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
            'frecuencia': forms.Select(attrs={'class': 'form-control'}),
            'tiempo': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class RepuestosplanmpForm(forms.ModelForm):
    class Meta:
        model = RepuestosPlanMp
        fields = '__all__'
        exclude = ['fecharegistro','idplanmp']
        widgets = {
            'idplanmp': forms.Select(attrs={'class': 'form-control'}),
            'idrepuesto': forms.Select(attrs={'class': 'form-control'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control','style':'width:30%'}),
            'observaciones': forms.Textarea(attrs={'rows': 4,'class': 'form-control'}),

        }