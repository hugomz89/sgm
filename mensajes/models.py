"""

from django.db import models
from django.contrib.auth.models import User
from activos.models import Activo
from datetime import datetime

class Mensaje(models.Model):
    fecha=models.DateTimeField(default=datetime.now())
    activo=models.ForeignKey(Activo,on_delete=models.DO_NOTHING,null=True,blank=True)
    mensaje=models.CharField(max_length=400)
    imagen=models.ImageField(upload_to="codigo/%Y/%m/%d",blank=True,null=True)
    creado_por = models.ForeignKey(User,null=True,blank=True,on_delete=models.CASCADE)
    estado=models.CharField(max_length=30,null=True,blank=True)

    def __str__(self,):
        return '%s'% self.activo

"""