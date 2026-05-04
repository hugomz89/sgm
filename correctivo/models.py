from django.db import models
from simple_history.models import HistoricalRecords
from django.contrib.auth.models import User
from activos.models import Activo
from mensajes.models import Mensaje

class Correctivo(models.Model):
    activo=models.ForeignKey(Activo,on_delete=models.DO_NOTHING,blank=True, null=True)
    detalle=models.CharField(max_length=200,blank=True,null=True)
    fecha = models.DateTimeField(null=True,blank=True)
    emitio=models.ForeignKey(User,related_name="emitio",on_delete=models.DO_NOTHING,blank=True,null=True)
    realizado=models.BooleanField(default=False,null=True,blank=True)
    id_mensaje=models.ForeignKey(Mensaje, on_delete=models.DO_NOTHING,null=True,blank=True)
    realizo=models.ForeignKey(User,related_name="realizo",on_delete=models.DO_NOTHING,blank=True,null=True)
    fecha_sol=models.DateTimeField(null=True,blank=True)
    fecha_cierre=models.DateTimeField(null=True,blank=True)
    solucion=models.CharField(max_length=300,null=True,blank=True)
    observaciones=models.CharField(max_length=300,null=True,blank=True)
    accion_prev=models.CharField(max_length=300,null=True,blank=True)
    responsable_accion=models.ForeignKey(User,on_delete=models.DO_NOTHING,blank=True,null=True)
    

    def __str__(self,):
        return '%s'% self.activo

class MotivoFalla(models.Model):
    motivo=models.CharField(max_length=100)
    observaciones=models.CharField(max_length=300,null=True,blank=True)

    def __str__(self,):
        return '%s'% self.motivo
