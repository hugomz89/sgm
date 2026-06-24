from django import forms
from .models import Activo,Celda,Sector,Agrupador,Ficharepuesto

class ItemForm(forms.ModelForm):
    class Meta:
        model = Activo
        fields = '__all__'
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
            'fecha_ini': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            ),
            'fecha_fin': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            ),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

    
class CeldaForm(forms.ModelForm):
    class Meta:
        model = Celda
        fields = ['celda','comentario']
        labels = {
            'comentario': 'Observaciones',
        }
        widgets = {
            'celda': forms.TextInput(attrs={'class': 'form-control'}),
            'comentario': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

class SectorForm(forms.ModelForm):
    class Meta:
        model = Sector
        fields = ['sector','comentario']
        labels = {
            'comentario': 'Observaciones',
        }
        widgets = {
            'sector': forms.TextInput(attrs={'class': 'form-control'}),
            'comentario': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }

class AgrupadorForm(forms.ModelForm):
    class Meta:
        model = Agrupador
        fields = ['agrupador','observaciones']
        widgets = {
            'agrupador': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

class FicharepuestoForm(forms.ModelForm):
    class Meta:
        model = Ficharepuesto
        fields = '__all__'
        widgets={
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'})
        }

class ImportExcelForm(forms.Form):
    archivo = forms.FileField(label="Selecciona un archivo Excel (.xlsx)")


