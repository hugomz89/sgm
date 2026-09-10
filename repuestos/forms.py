from django import forms
from .models import Proveedor,Unidades,Tiporep,Repuestos,Stock,Compras


from django import forms

class ImagenWidget(forms.ClearableFileInput):
    initial_text = "Imagen actual"
    input_text = "Cambiar imagen"
    clear_checkbox_label = "Eliminar imagen"
class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['proveedor','razonsocial','cuit','contacto','telefono1','telefono2','email1','email2','observaciones']
        widgets = {
            'proveedor': forms.TextInput(attrs={'class': 'form-control'}),
            'razonsocial': forms.TextInput(attrs={'class': 'form-control'}),
            'cuit': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono1': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono2': forms.TextInput(attrs={'class': 'form-control'}),
            'email1': forms.EmailInput(attrs={'class': 'form-control'}),
            'email2': forms.EmailInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }
class ComprasForm(forms.ModelForm):
    class Meta:
        model = Compras
        fields = '__all__'  
        widgets = {
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
            'fecha': forms.DateInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                },
                format='%Y-%m-%d'
            ),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),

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
           'tipo': forms.Select(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
            'aplicacion': forms.Select(attrs={'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'stockmin': forms.NumberInput(attrs={'class': 'form-control'}),
            'stockactual': forms.NumberInput(attrs={'class': 'form-control','readonly': 'readonly'}),
            'observaciones': forms.Textarea(attrs={'rows': 3,'class': 'form-control'}),
            "imagen": ImagenWidget(attrs={
                "class": "form-control", "style":"width:70%"
            }),
        }

class SearchLibroForm(forms.Form):
    querycom = forms.CharField(label='Ingresar el nombre del repuesto a buscar', widget=forms.TextInput(attrs={'size': 32, 'class': 'form- control'}))

class StockForm(forms.ModelForm):
    class Meta:
        model=Stock
        fields='__all__'
        exclude = ['ordencorrect','ordenprog','fecharegistro','usuario']
        widgets = {
            'fecha': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                },
                format='%Y-%m-%dT%H:%M'
            ),
            'articulo': forms.Select(attrs={'class': 'form-control'}),
           'cantidad': forms.NumberInput(attrs={
                    'class': 'form-control'
                }),
            'tipo': forms.Select(attrs={'class': 'form-control'}),

            'observaciones': forms.Textarea(attrs={'class': 'form-control','rows': 4}),
        }

