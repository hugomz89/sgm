from django import forms
from .models import Proveedor,Unidades,Tiporep,Repuestos,Stock

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['proveedor','razonsocial','cuit','contacto','telefono1','telefono2','email1','email2','observaciones']
        widgets = {

            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }
        

class UnidadForm(forms.ModelForm):
    class Meta:
        model=Unidades
        fields=['unidad','observaciones']
        widgets = {
            'unidad': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }

class TipoRepForm(forms.ModelForm):
    class Meta:
        model=Tiporep
        fields=['tipo','observaciones']
        widgets = {
            'tipo': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }

class RepuestoForm(forms.ModelForm):
    class Meta:
        model=Repuestos
        fields=['codigo','tipo','descripcion','imagen','aplicacion','precio','estado','proveedor','stockmin','stockactual','critico','observaciones']
        widgets = {
           'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
            'precio': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
        }

class SearchLibroForm(forms.Form):
    querycom = forms.CharField(label='Ingresar el nombre del repuesto a buscar', widget=forms.TextInput(attrs={'size': 32, 'class': 'form- control'}))

class StockForm(forms.ModelForm):
    class Meta:
        model=Stock
        fields='__all__'
