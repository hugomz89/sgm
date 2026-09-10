from django.db import models
from activos.models import Activo

class Gravedad(models.Model):
    gravedad=models.CharField(unique=True,max_length=50,db_index=True)
    valor=models.FloatField(default=0)
    observaciones=models.CharField(max_length=200,blank=True,null=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.gravedad


class Urgencia(models.Model):
    urgencia=models.CharField(unique=True,max_length=50,db_index=True)
    valor=models.FloatField(default=0)
    observaciones=models.CharField(max_length=200,blank=True,null=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.urgencia
    
    
class Tendencia(models.Model):
    tendencia=models.CharField(unique=True,max_length=50,db_index=True)
    valor=models.FloatField(default=0)
    observaciones=models.CharField(max_length=200,blank=True,null=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.tendencia

class Accion(models.Model):
    accion=models.CharField(unique=True,max_length=50,db_index=True)
    observaciones=models.CharField(max_length=200,blank=True,null=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.accion

class Planaccion(models.Model):
    accionplan=models.CharField(unique=True,max_length=50,db_index=True)
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.accionplan

class MatrizGUT(models.Model):
    fecha=models.DateField(blank=True,null=True)
    activo=models.ForeignKey(Activo,on_delete=models.DO_NOTHING)
    gravedad=models.ForeignKey(Gravedad,on_delete=models.DO_NOTHING)
    urgencia=models.ForeignKey(Urgencia,on_delete=models.DO_NOTHING)
    tendencia=models.ForeignKey(Tendencia,on_delete=models.DO_NOTHING)
    accion=models.ForeignKey(Accion,on_delete=models.DO_NOTHING,blank=True,null=True)
    observaciones=models.CharField(max_length=200,blank=True,null=True)
    slug=models.SlugField(db_index=True,blank=True,null=True)

    def __str__(self,):
        return '%s'% self.activo
    
    @property
    def resultado(self):
        return self.gravedad.valor * self.urgencia.valor * self.tendencia.valor