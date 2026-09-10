from django import forms
from .models import Gravedad,Urgencia,Tendencia,MatrizGUT,Accion,Planaccion

    
class GravedadForm(forms.ModelForm):
    class Meta:
        model = Gravedad
        fields = "__all__"
        widgets = {
            'gravedad': forms.TextInput(attrs={'class': 'form-control'}),
            'valor': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

class UrgenciaForm(forms.ModelForm):
    class Meta:
        model = Urgencia
        fields = "__all__"
        widgets = {
            'urgencia': forms.TextInput(attrs={'class': 'form-control'}),
            'valor': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

class TendenciaForm(forms.ModelForm):
    class Meta:
        model = Tendencia
        fields = "__all__"
        widgets = {
            'tendencia': forms.TextInput(attrs={'class': 'form-control'}),
            'valor': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }
class AccionForm(forms.ModelForm):
    class Meta:
        model = Accion
        fields = "__all__"

class MatrizGUTForm(forms.ModelForm):
    class Meta:
        model = MatrizGUT
        fields = "__all__"
        widgets = {'fecha': forms.DateInput(
                format='%Y/%m/%d',
                attrs={'type': 'date'}
            )
        }

class PlanaccionForm(forms.ModelForm):
    class Meta:
        model = Planaccion
        fields = "__all__"


class ImportExcelForm(forms.Form):
    archivo = forms.FileField(label="Selecciona un archivo Excel (.xlsx)")