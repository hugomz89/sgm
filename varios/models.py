from django.db import models

class Turnos(models.Model):
    turno=models.CharField(unique=True,max_length=25)
    horainicio=models.TimeField()
    horafin=models.TimeField()
    observaciones=models.CharField( max_length=200,blank=True,null=True)

    def __str__(self):
        return '%s'% self.turno
    

