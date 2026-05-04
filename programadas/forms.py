from .models import Ordenprog
from django import forms



class OrdenprogForm(forms.ModelForm):
    class Meta:
        model = Ordenprog
        fields = '__all__'



