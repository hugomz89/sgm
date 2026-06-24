from django.db import models
from activos.models import Activo

class Frecuencia(models.Model):
    frecuencia=models.IntegerField(unique=True)
    observaciones=models.CharField(max_length=100,null=True,blank=True)
    def __str__(self,):
        return '%s'% self.frecuencia
    

class Origen(models.Model):
    origen=models.CharField(unique=True,max_length=50)
    observaciones=models.CharField(max_length=100,null=True,blank=True)
    def __str__(self,):
        return '%s'% self.origen

class ProveedorServ(models.Model):

    proveedor=models.CharField(max_length=50,db_index=True)
    razonsocial=models.CharField(max_length=30,db_index=True,null=True,blank=True)
    cuit=models.CharField(max_length=30,db_index=True,null=True,blank=True)
    contacto=models.CharField(max_length=30,db_index=True,null=True,blank=True)
    telefono1=models.CharField(max_length=30,db_index=True,null=True,blank=True)
    telefono2=models.CharField(max_length=30,db_index=True,null=True,blank=True)
    email1=models.EmailField(max_length=30,db_index=True,null=True,blank=True)
    email2=models.EmailField(max_length=30,db_index=True,null=True,blank=True)
    observaciones=models.CharField(max_length=200,db_index=True,null=True,blank=True)

    def __str__(self,):
        return '%s'% self.proveedor


class Preventivo(models.Model):
    interno='Interno'
    externo='Externo'
    TIPOMANT=(
            (interno,'Interno'),
            (externo,'Externo')
    )
    fechaRegistro = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    activo=models.ForeignKey(Activo,on_delete=models.DO_NOTHING)
    tarea=models.CharField(max_length=100)
    descripcion=models.CharField(max_length=300)
    tipomant=models.CharField(max_length=20,choices=TIPOMANT,default=interno)
    proveedor=models.ForeignKey(ProveedorServ,on_delete=models.DO_NOTHING,null=True,blank=True)
    frecuencia=models.ForeignKey(Frecuencia,on_delete=models.DO_NOTHING)
    vigente=models.BooleanField()
    tiempo=models.FloatField(null=True,blank=True)

    identificador = models.CharField(
        max_length=255,
        editable=False,
        blank=True
    )

    def generar_identificador(self):
        activo = self.activo or "sin-activo"
        tarea = (self.tarea or "").strip().replace(" ", "-").lower()
        frecuencia=str(self.frecuencia)

        return f"{activo}-{tarea}-{frecuencia}"

    def save(self, *args, **kwargs):
        if not self.identificador:
            self.identificador = self.generar_identificador()
        super().save(*args, **kwargs)

    def __str__(self,):
        return '%s'% f'{self.activo} - {self.tarea} - {self.frecuencia} días'
    
class Ordenplanmp(models.Model):
    activo = models.ForeignKey(Activo, on_delete=models.DO_NOTHING)
    
    descripcion = models.CharField(max_length=300)
    orden = models.ForeignKey(Preventivo, on_delete=models.DO_NOTHING)

    fecha_generada = models.DateTimeField(auto_now_add=True)
    realizado = models.BooleanField(default=False)

    def __str__(self):
        return f"Orden de {self.activo} - {self.tarea} ({self.fecha_generada})"
    


class RepuestosPlanMp(models.Model):
    fecharegistro=models.DateTimeField(auto_now_add=True)
    idplanmp=models.ForeignKey(Preventivo,on_delete=models.DO_NOTHING,null=True,blank=True)
    idrepuesto=models.ForeignKey('repuestos.Repuestos',on_delete=models.DO_NOTHING)
    cantidad=models.FloatField()
    observaciones=models.CharField(max_length=300,null=True, blank=True)

    def __str__(self,):
        return f"{self.idplanmp} - {self.idrepuesto}"

