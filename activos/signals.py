# orders/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from notificaciones.models import Notification
from .models import Activo
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Activo
from notificaciones.models import Notification


"""
@receiver(post_save, sender=Activo)
def notificar_creacion_activo(sender, instance, created, **kwargs):
    if not created:
        return

    creador = instance.creado_por  # o el campo correcto
    usuarios = User.objects.exclude(id=creador.id)

    for user in usuarios:
        Notification.objects.create(
            user=user,
            title="Nuevo mensaje",
            message=f"Se creó el activo '{instance.codigo}'"
        )



@receiver(post_save, sender=Activo)
def notificar_creacion_activo(sender, instance, created, **kwargs):
    if not created:
        return

    creador = instance.creado_por
    usuarios = User.objects.exclude(id=creador.id)

    for user in usuarios:
        Notification.objects.create(
            user=user,
            title="Nuevo mensaje",
            message=f"Se creó el activo '{instance.codigo}'",
            type=Notification.SYSTEM
        )


        """


