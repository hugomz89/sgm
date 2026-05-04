from django.shortcuts import render
from .models import PreguntasFrecuentes
from django.views.generic import View

class PreguntasFrecuentesVista(View):
    template = "presentacion/preguntas_frecuentes.html"

    def get(self, request):
        params = {}
        preguntas = PreguntasFrecuentes.objects.all()
        params["preguntas"]=preguntas
        return render(request, self.template, params)
