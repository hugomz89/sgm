from django.db import models
from activos.models import Activo
from usuarios.models import Datosusuario
from preventivo.models import Origen,Preventivo
from preventivo.models import ProveedorServ
from preventivo.models import Frecuencia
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
    fecha_generada = models.DateTimeField(auto_now_add=True)
    frecuencia=models.ForeignKey(Frecuencia,on_delete=models.DO_NOTHING,blank=True,null=True)
    realizado = models.BooleanField(default=False)
    responsable=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING, related_name='user_asignado',null=True,blank=True)
    proveedor=models.ForeignKey(ProveedorServ,on_delete=models.DO_NOTHING,blank=True, null=True)
    observaciones = models.CharField(max_length=300,null=True,blank=True)
    idplanmp=models.ForeignKey(Preventivo,on_delete=models.DO_NOTHING,null=True,blank=True)

    """
    def generar_identificador(self):
        activo = self.activo_id or "sin-activo"
        tarea = (self.tarea or "").strip().replace(" ", "-").lower()
        tiempo = self.tiempo or 0
        frecuencia=str(self.frecuencia)

        print(frecuencia)


        return f"{activo}-{tarea}-{frecuencia}"


    def save(self, *args, **kwargs):
        if not self.identificador:
            self.identificador = self.generar_identificador()
        super().save(*args, **kwargs)
    """
    def __str__(self):
        return f" {self.activo} - {self.tarea} ({self.fecha_generada})"

class OrdenParcial(models.Model):
    idordenprog=models.ForeignKey(Ordenprog,on_delete=models.DO_NOTHING,null=True, blank=True)
    registro=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.DO_NOTHING,null=True, blank=True)
    fechainicio=models.DateTimeField(null=True, blank=True)
    fechafin=models.DateTimeField(null=True, blank=True)
    comentarios=models.CharField(max_length=250,null=True, blank=True)

    def __str__(self):
        return self.idordenprog
    