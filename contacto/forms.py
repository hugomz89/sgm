from django import forms
from django.forms import ModelForm
from contacto.models import Consulta
from django import forms
from captcha.fields import CaptchaField

# pip install django-simple-captcha
class ConsultaForm(ModelForm):

    captcha = CaptchaField()

    class Meta:
        model = Consulta
        fields = [
            "nombre",
            "descripcion",
            "mail",
            "telefono",

        ]

        labels = {
            "nombre": "Nombre",
            "descripcion": "Detalle de la consulta",
            "mail": "Email",
            "telefono": "Teléfono"
        }

        help_texts = {
            "nombre": "Ingresa tu nombre y apellido.",
            "descripcion": "Explica tu consulta con el mayor detalle posible.",
            "mail": "Usaremos este correo para responderte.",
            "telefono": "Incluye código de área si es necesario.",
        }

    def send_email(self):

        nombre = self.cleaned_data["nombre"]
        descripcion = self.cleaned_data["descripcion"]
        mail = self.cleaned_data["mail"]
        telefono = self.cleaned_data["telefono"]

        print("enviando datos")
        print(nombre, descripcion, mail, telefono)
