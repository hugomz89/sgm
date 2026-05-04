# orders/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from notificaciones.models import Notification
from django.contrib.auth.models import User
from .services import enviar_push

@receiver(post_save, sender=Notification)
def notificar_creacion_mensaje(sender, instance, created, **kwargs):
    # Solo cuando se crea
    if not created:
        return
    
    if instance.type==Notification.NUEVO:
        return


    # ❗ Ignorar notificaciones del sistema
    if instance.type == Notification.SYSTEM:
        return

    creador = instance.user
    print(creador)
    if not creador:
        return

    usuarios = User.objects.exclude(id=creador.id)

    for user in usuarios:
        Notification.objects.create(
            user=user,
            title="Nuevo mensaje",
            message=instance.message,
            type=Notification.SYSTEM
        )


@receiver(post_save, sender=Notification)
def notificar_android(sender, instance, created, **kwargs):
    if not created:
        return

    if instance.type != Notification.SYSTEM:
        return

    enviar_push(
        instance.user,
        instance.title,
        instance.message
    )

