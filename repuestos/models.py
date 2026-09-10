from django.db import models
from activos.models import Activo
from correctivo.models import Correctivo
from programadas.models import Ordenprog
from datetime import datetime
from django.contrib.auth.models import User
from django.conf import settings


class Proveedor(models.Model):
    proveedor=models.CharField(max_length=50,db_index=True)
    razonsocial=models.CharField(max_length=30,db_index=True, blank=True, null=True)
    cuit=models.CharField(max_length=30,db_index=True, blank=True, null=True)
    contacto=models.CharField(max_length=30,db_index=True, blank=True, null=True)
    telefono1=models.CharField(max_length=30,db_index=True, blank=True, null=True)
    telefono2=models.CharField(max_length=30,db_index=True, blank=True, null=True)
    email1=models.EmailField(max_length=30,db_index=True, blank=True, null=True)
    email2=models.EmailField(max_length=30,db_index=True, blank=True, null=True)
    observaciones=models.CharField(max_length=200,db_index=True, blank=True, null=True)

    def __str__(self,):
        return '%s'% self.proveedor


class Tiporep(models.Model):
    tipo=models.CharField(unique=True,max_length=50,db_index=True)
    observaciones=models.CharField(max_length=200,db_index=True,null=True,blank=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.tipo

class Repuestos(models.Model):

    Borrador = "Borrador"
    Publicado = "Publicado"
    Retirado = "Retirado"
    APROBACION_PRODUCTO = (
        (Borrador, "Borrador"),
        (Publicado, "Publicado"),
        (Retirado, "Retirado"),
    )

    codigo=models.CharField(unique=True,max_length=50,db_index=True)
    tipo=models.ForeignKey(Tiporep,on_delete=models.DO_NOTHING)
    descripcion=models.CharField(max_length=200)
    imagen = models.ImageField(upload_to="repuesto/%Y/%m/%d", blank=True, null=True)
    aplicacion=models.ForeignKey(Activo,on_delete=models.DO_NOTHING)
    precio=models.FloatField()
    proveedor=models.ForeignKey(Proveedor,on_delete=models.DO_NOTHING)
    stockmin=models.FloatField()
    stockactual=models.FloatField(null=True,blank=True)
    critico=models.BooleanField()
    estado = models.CharField(
        max_length=10, choices=APROBACION_PRODUCTO, default="Borrador"
    )
    observaciones=models.CharField(max_length=200,db_index=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% f"{self.codigo} - {self.tipo} - {self.descripcion}"
    
    def get_absolute_url(self):
        return f"/repuestos/tienda/ver_producto/{self.codigo}/"


class Unidades(models.Model):
    unidad=models.CharField(unique=True,max_length=20,db_index=True)
    observaciones=models.CharField(max_length=200,db_index=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.unidad

class Compras(models.Model):
    fecha=models.DateField(auto_now_add=True)
    numcotizacion=models.CharField(max_length=20,db_index=True,null=True)
    fechacot=models.DateField(null=True)
    proveedor=models.ForeignKey(Proveedor,on_delete=models.DO_NOTHING,null=True)
    solicito=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.DO_NOTHING)
    precio=models.FloatField(null=True,blank=True)
    numsolped=models.CharField(max_length=20,db_index=True,null=True,blank=True)
    fechasolped=models.DateField(auto_now=True,null=True,blank=True)
    numnp=models.CharField(max_length=20,db_index=True,null=True,blank=True)
    fechanp=models.DateField(auto_now=True,null=True,blank=True)
    numremito=models.CharField(max_length=20,db_index=True,null=True,blank=True)
    observaciones=models.CharField(max_length=200,db_index=True,null=True,blank=True)

    def __str__(self,):
        return '%s'% self.numcotizacion
    
class Stock(models.Model):
    fecharegistro=models.DateTimeField(auto_now_add=True)
    fecha=models.DateTimeField(null=True,blank=True)
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.DO_NOTHING)
    articulo=models.ForeignKey(Repuestos,on_delete=models.DO_NOTHING)
    cantidad=models.FloatField()
    ordencorrect=models.ForeignKey(Correctivo,on_delete=models.DO_NOTHING,null=True, blank=True)
    ordenprog=models.ForeignKey(Ordenprog,on_delete=models.DO_NOTHING,null=True, blank=True)
    Alta = "Alta"
    Baja = "Baja"
    movimiento = (
        (Alta, "Alta"),
        (Baja, "Baja"),
    )
    tipo=models.CharField(choices=movimiento,default=Baja,null=True,blank=True)
    observaciones=models.CharField(max_length=200,db_index=True,null=True,blank=True)
    def __str__(self,):
        return '%s'% self.articulo