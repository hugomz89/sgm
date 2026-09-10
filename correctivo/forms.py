from django import forms
from .models import Correctivo,MotivoFalla

class CorrectivoForm(forms.ModelForm):
    class Meta:
        model = Correctivo
        fields = '__all__'



        widgets = {
            'activo': forms.Select(attrs={
            'class': 'form-select',
            'style': 'width: 500px; border-radius: 8px;',
        }),
            'fecha': forms.TextInput(attrs={'class': 'form-control','style': 'width: 200px; border-radius: 8px;'}),
                    'emitio': forms.Select(attrs={
            'class': 'form-select',
            'style': 'width: 500px; border-radius: 8px;',
        }),
            'realizado': forms.Select(
                choices=[
                    (True, 'Sí'),
                    (False, 'No'),
                ],
                attrs={
                    'class': 'form-select',
                    'style': 'width: 500px; border-radius: 8px;',
                }
            ),
                                'realizo': forms.Select(attrs={
            'class': 'form-select',
            'style': 'width: 500px; border-radius: 8px;',
        }),

            'detalle': forms.Textarea(attrs={'rows': 2,'class': 'form-control','style': 'width: 500px'}),
                        'solucion': forms.Textarea(attrs={'rows': 2,'class': 'form-control','style': 'width: 500px'}),
                        'accion_prev': forms.Textarea(attrs={'rows': 2,'class': 'form-control','style': 'width: 500px'}),
                        'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control','style': 'width: 500px'}),
                    'responsable_accion': forms.Select(attrs={
            'class': 'form-select',
            'style': 'width: 500px; border-radius: 8px;',
        }),
        'fecha_sol': forms.TextInput(attrs={'class': 'form-control','style': 'width: 200px; border-radius: 8px;'}),
        'fecha_cierre': forms.TextInput(attrs={'class': 'form-control','style': 'width: 200px; border-radius: 8px;'}),
        }

class MotivoFallaForm(forms.ModelForm):
    class Meta:
        model = MotivoFalla
        fields = '__all__'
        widgets={
            'motivo': forms.TextInput(attrs={'rows': 2,'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'})
        }


