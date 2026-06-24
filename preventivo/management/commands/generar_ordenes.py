from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from preventivo.models import Preventivo
from programadas.models import Ordenprog




class Command(BaseCommand):
    help = 'Genera órdenes tomando datos del modelo Preventivo'

    def handle(self, *args, **kwargs):
        hoy = timezone.now().date()

        preventivos = Preventivo.objects.filter(vigente=True)

        for p in preventivos:

            # Buscar última orden generada para ese preventivo
            #ultima = Ordenprog.objects.filter(identificador=p).order_by('-fecha_generada').first()
            ultima = Ordenprog.objects.filter(idplanmp=p).order_by('-fecha_generada').first()
            print(f'Última{ultima}')
            print(timezone.now())

            # Caso 1: no existe orden previa → se crea hoy
            if not ultima:
                Ordenprog.objects.create(
                    #identificador=p.identificador,
                    idplanmp=p,
                    activo=p.activo,
                    tarea=p.tarea,
                    descripcion=p.descripcion,
                    frecuencia=p.frecuencia,
                    tiempo=p.tiempo
                )
                print(f"[CREADA] Primera orden para {p.activo} - {p.tarea}")
                continue

            hoy = timezone.now()
            fecha = ultima.fecha_generada

            delta = hoy - fecha

            dias = delta.total_seconds() / 60

            if dias >= 1:
                Ordenprog.objects.create(
                    #identificador=p.identificador,
                    idplanmp=p,
                    activo=p.activo,
                    tarea=p.tarea,
                    descripcion=p.descripcion,
                    frecuencia=p.frecuencia,
                    tiempo=p.tiempo
                )
                print(f"[CREADA] Nueva orden para {p.activo} - {p.tarea} (última hace {dias} días)")
            else:
                print(f"[NO] {p.activo} - {p.tarea} (última hace {dias} días)")
