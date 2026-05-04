from django.db import models
from activos.models import Activo
from usuarios.models import Datosusuario
from preventivo.models import Origen
from preventivo.models import ProveedorServ
from django.conf import settings


class Ordenprog(models.Model):
    interno='Interno'
    externo='Externo'
    TIPOMANT=(
            (interno,'Interno'),
            (externo,'Externo')
    )
    activo = models.ForeignKey(Activo, on_delete=models.DO_NOTHING,null=True)
    registro = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING,related_name='user_que_registra', null=True,blank=True,editable=False
    )
    solicito=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING, related_name='user_que_solicita',null=True,blank=True)
    origen=models.ForeignKey(Origen,on_delete=models.DO_NOTHING,blank=True,null=True)
    tarea=models.CharField(max_length=100,null=True,blank=True)
    descripcion = models.CharField(max_length=300)
    tiempo=models.FloatField(null=True,blank=True)
    tipomant=models.CharField(max_length=20,choices=TIPOMANT,default=interno)
    fecha_generada = models.DateField(auto_now_add=True)
    realizado = models.BooleanField(default=False)
    responsable=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING, related_name='user_asignado',null=True,blank=True)
    proveedor=models.ForeignKey(ProveedorServ,on_delete=models.DO_NOTHING,blank=True, null=True)
    observaciones = models.CharField(max_length=300,null=True,blank=True)

    def __str__(self):
        return f"Orden de {self.activo} - {self.tarea} ({self.fecha_generada})"