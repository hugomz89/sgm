from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField
from simple_history.models import HistoricalRecords

class PreguntasFrecuentes(models.Model):

    pregunta = models.CharField(max_length=160, blank=True, null=True)
    descripcion = models.TextField( blank=True, null=True)
    contenido = RichTextUploadingField('contenido', blank=True, null=True)
    history = HistoricalRecords()
    
    class Meta:
        verbose_name = "Preguntas Frecuentes"
        verbose_name_plural = "Preguntas Frecuentes"
