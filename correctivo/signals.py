# orders/signals.py
from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from notificaciones.models import Notification
from mensajes.models import Mensaje
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Correctivo
from django.urls import reverse

@receiver(pre_save, sender=Correctivo)
def guardar_estado_anterior(sender, instance, **kwargs):
    if instance.pk:
        instance._estado_anterior = (
            Correctivo.objects
            .filter(pk=instance.pk)
            .values_list("realizado", flat=True)
            .first()
        )
    else:
        instance._estado_anterior = None


@receiver(post_save, sender=Correctivo)
def notificar_resuelto(sender, instance, created, **kwargs):
    if created:
        return  # nunca al crear

    estado_anterior = getattr(instance, "_estado_anterior", None)

    # SOLO cuando pasa de False → True
    if estado_anterior is False and instance.realizado is True:


        creador = instance.realizo  # o el campo correcto
        usuarios = User.objects.exclude(id=creador.id)

        for user in usuarios:
            Notification.objects.create(
                user=user,
                title="Correctivo resuelto",
                message=instance.detalle,
                type=Notification.SYSTEM,
                estado=instance.realizado
            )

        Notification.objects.create(
                user=creador, 
                title="Nuevo Mensaje",
                
                message=instance.detalle or "El correctivo fue resuelto",
                type=Notification.NUEVO,
                read=True,
                estado="Resuelto",
                correctivoid=reverse("editar_correctivo", args=[instance.id])
            )










