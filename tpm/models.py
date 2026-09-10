from django.db import models
from activos.models import Activo
from preventivo.models import Frecuencia
from repuestos.models import Repuestos
from django.conf import settings


# Create your models here.

class Tpm(models.Model):
    fechaRegistro=models.DateTimeField(auto_now=True)
    registro=models.ForeignKey(settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING,related_name='usuario_que_registra', null=True,blank=True,editable=False)
    tarea=models.CharField(max_length=150)
    codigo=models.ForeignKey(Activo, related_name="codigotpm", on_delete=models.DO_NOTHING)
    descripcion=models.CharField(max_length=300)
    frecuencia=models.ForeignKey(Frecuencia,on_delete=models.DO_NOTHING)
    fechaObjetivo=models.DateTimeField()
    realizo=models.ForeignKey(settings.AUTH_USER_MODEL,related_name='usuario_que_realiza',
        on_delete=models.DO_NOTHING)
    checkbox=models.BooleanField(blank=True,default=False)
    observaciones=models.CharField(max_length=300)

    def __str__(self):
        return f" {self.tarea} - {self.codigo}"


class Insumostpm(models.Model):
    tpm=models.ForeignKey(Tpm,on_delete=models.DO_NOTHING)
    repuesto=models.ForeignKey(Repuestos,on_delete=models.DO_NOTHING)
    cantidad=models.FloatField()
    observaciones=models.CharField(max_length=200,null=True,blank=True)

    def __str__(self):
        return f" {self.tpm} - {self.repuesto}"