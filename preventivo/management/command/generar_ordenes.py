from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from preventivo.models import Preventivo, OrdenPreventivo

class Command(BaseCommand):
    help = 'Genera órdenes tomando datos del modelo Preventivo'

    def handle(self, *args, **kwargs):
        hoy = timezone.now().date()

        preventivos = Preventivo.objects.filter(vigente=True)

        for p in preventivos:

            # Buscar última orden generada para ese preventivo
            ultima = OrdenPreventivo.objects.filter(preventivo=p).order_by('-fecha_generada').first()

            # Caso 1: no existe orden previa → se crea hoy
            if not ultima:
                OrdenPreventivo.objects.create(
                    preventivo=p,
                    activo=p.activo,
                    tarea=p.tarea,
                    descripcion=p.descripcion
                )
                print(f"[CREADA] Primera orden para {p.activo} - {p.tarea}")
                continue

            # Caso 2: existe orden → revisar fecha
            dias = (hoy - ultima.fecha_generada).days

            if dias >= 7:
                OrdenPreventivo.objects.create(
                    preventivo=p,
                    activo=p.activo,
                    tarea=p.tarea,
                    descripcion=p.descripcion
                )
                print(f"[CREADA] Nueva orden para {p.activo} - {p.tarea} (última hace {dias} días)")
            else:
                print(f"[NO] {p.activo} - {p.tarea} (última hace {dias} días)")
