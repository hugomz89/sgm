from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from usuarios.models import RolesUsuarios

class CreateUserForm(UserCreationForm):
    class Meta:
        model=User
        fields=["username", "email", "password1", "password2"]


class RolesForm(forms.ModelForm):
    class Meta:
        model=RolesUsuarios
        fields=["rol","observaciones"]
        widgets = {
            'rol': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 2,'class': 'form-control'}),
        }