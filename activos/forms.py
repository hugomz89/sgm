from django import forms
from .models import Activo,Celda,Sector,Agrupador,Ficharepuesto

class ImagenWidget(forms.ClearableFileInput):
    initial_text = "Imagen actual"
    input_text = "Cambiar imagen"
    clear_checkbox_label = "Eliminar imagen"

class ItemForm(forms.ModelForm):
    class Meta:
        model = Activo
        fields = '__all__'
        exclude=['creado_por']
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows':2,'class': 'form-control'}),
            'sector': forms.Select(attrs={'class': 'form-control'}),
            'celda': forms.Select(attrs={'class': 'form-control'}),
            'agrupador': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'fecha_ini': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            ),
            'fecha_fin': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            ),
            'potencia': forms.NumberInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
            "imagen": ImagenWidget(attrs={
                "class": "form-control", "style":"width:70%"
            }),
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
            'activo': forms.Select(attrs={'class': 'form-control'}),
            'repuesto': forms.Select(attrs={'class': 'form-control'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control'}),
            'aplicacion': forms.Textarea(attrs={'rows': 1,'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'})
        }

class ImportExcelForm(forms.Form):
    archivo = forms.FileField(label="Selecciona un archivo Excel (.xlsx)")


