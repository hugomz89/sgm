from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Repuestos
from PIL import Image
import os

@receiver(post_save, sender=Repuestos)
def resize_imagen_repuesto(sender, instance, **kwargs):

    if instance.imagen:  # Si tiene imagen
        imagen_path = instance.imagen.path

        try:
            img = Image.open(imagen_path)

            max_size = (50, 50)  # Tamaño máximo permitido
            img.thumbnail(max_size)  # Redimensiona manteniendo proporción

            img.save(imagen_path)  # Sobrescribe la imagen
        except Exception as e:
            print("ERROR REDIMENSIONANDO:", e)
