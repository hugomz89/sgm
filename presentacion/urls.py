from django.urls import path
from presentacion.views import PreguntasFrecuentesVista

urlpatterns = [
    path("preguntas_frecuentes", PreguntasFrecuentesVista.as_view(), name="preguntas_frecuentes"),
]


