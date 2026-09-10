from django.db import models
from simple_history.models import HistoricalRecords
from django.contrib.auth.models import User

class Sector(models.Model):
    sector=models.CharField(unique=True,max_length=50,db_index=True)
    comentario=models.CharField(max_length=200,blank=True,null=True)
    history = HistoricalRecords()
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.sector

class Celda(models.Model):
    celda=models.CharField(unique=True,max_length=50,db_index=True)
    comentario=models.CharField(max_length=200,blank=True,null=True)
    history = HistoricalRecords()
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.celda

class Agrupador(models.Model):
    agrupador=models.CharField(unique=True,max_length=50,db_index=True)
    observaciones=models.CharField(max_length=200,null=True,blank=True)
    history = HistoricalRecords()
    slug=models.SlugField(db_index=True)

    def __str__(self,):
        return '%s'% self.agrupador


class Activo(models.Model):
    en_servicio='Activo'
    dado_de_baja='Dado de baja'
    falta_estado=None
    ESTADOS=(
            (en_servicio,'Activo'),
            (dado_de_baja,'Dado de baja'),
            (falta_estado,None)
    )

    codigo=models.CharField('Código',unique=True,max_length=10)
    descripcion=models.CharField('Descripción',null=True,blank=True,max_length=100)
    sector=models.ForeignKey(Sector,on_delete=models.DO_NOTHING,null=True,blank=True)
    celda=models.ForeignKey(Celda,on_delete=models.DO_NOTHING,null=True,blank=True)
    agrupador=models.ForeignKey(Agrupador,on_delete=models.DO_NOTHING,null=True,blank=True)
    activoAgrupador = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    estado=models.CharField(max_length=20,choices=ESTADOS,default='--',null=True,blank=True)
    fecha_ini=models.DateField('Fecha de alta',null=True,blank=True)
    fecha_fin=models.DateField('Fecha de baja',null=True,blank=True)
    observaciones=models.CharField('Observaciones',max_length=300,blank=True,null=True)
    critico=models.BooleanField(default=False,null=True,blank=True)
    tpm=models.BooleanField(default=False,null=True,blank=True)
    potencia=models.FloatField(null=True,blank=True)
    imagen=models.ImageField(upload_to="codigo/%Y/%m/%d",blank=True,null=True)
    history = HistoricalRecords()
    creado_por = models.ForeignKey(User,null=True,blank=True,on_delete=models.CASCADE)
    def __str__(self,):
        return '%s'% self.codigo
    
    def texto_embedding(self):
        return f"{self.codigo} {self.descripcion} {self.sector}"
    

class Ficharepuesto(models.Model):
    activo=models.ForeignKey(Activo,on_delete=models.DO_NOTHING,null=True,blank=True)
    repuesto=models.ForeignKey('repuestos.Repuestos',related_name='repuestoficha',on_delete=models.DO_NOTHING,null=True,blank=True)
    cantidad=models.FloatField(blank=True,null=True)
    aplicacion=models.CharField(blank=True,null=True)
    observaciones=models.CharField(max_length=200,blank=True,null=True)

    def __str__(self,):
        return '%s'% self.activo + self.repuesto

