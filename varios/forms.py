from django import forms
from varios.models import Turnos

class TurnosForm(forms.ModelForm):
    class Meta:
        model=Turnos
        fields = '__all__'
        widgets = {
            'turno': forms.TextInput(attrs={'class': 'form-control'}),
            'horainicio': forms.TimeInput(format='%H:%M', attrs={
                'type': 'time'
            }),
            'horafin': forms.TimeInput(format='%H:%M', attrs={
                'type': 'time'
            }),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }

