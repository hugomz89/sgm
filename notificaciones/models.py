# notifications/models.py

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
"""
class Notification(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    title = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} → {self.user.username}"

"""
# notificaciones/models.py
class Notification(models.Model):

    SYSTEM = "system"
    MESSAGE = "message"
    NUEVO = "new"

    TYPE_CHOICES = [
        (SYSTEM, "Sistema"),
        (MESSAGE, "Mensaje"),
        (NUEVO,"Nuevo")
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    message = models.TextField()
    imagen=models.ImageField(upload_to="codigo/%Y/%m/%d",blank=True,null=True)

    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default=SYSTEM
    )

    read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    correctivoid=models.CharField(max_length=255, blank=True, null=True)
    estado=models.CharField(max_length=30,null=True,blank=True)
    @property
    def puede_eliminar(self):
        return self.created_at >= timezone.now() - timedelta(minutes=1)
    def __str__(self):
        return f"{self.title} → {self.user.username}"
    


class FCMToken(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.token[:10]}"


