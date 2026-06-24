"""
from django.core.management.base import BaseCommand
from django_q.tasks import schedule
from django_q.models import Schedule
from django.utils import timezone


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        Schedule.objects.filter(
            name='generar-ordenes-cada-1-min'
        ).delete()

        schedule(
            'preventivo.tasks.ejecutar_generacion_ordenes',
            name='generar-ordenes-cada-1-min',
            schedule_type=Schedule.MINUTES,
            minutes=1,
            repeats=-1,
            next_run=timezone.now(),
        )

        self.stdout.write("Schedule creado")
"""
from django.core.management.base import BaseCommand
from django_q.tasks import schedule
from django_q.models import Schedule, OrmQ
from django.utils import timezone


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        # limpiar cola rota (CRÍTICO en tu caso)
        OrmQ.objects.all().delete()

        # eliminar schedule previo
        Schedule.objects.filter(
            name='generar-ordenes-cada-1-min'
        ).delete()

        # crear schedule nuevo
        schedule(
            'preventivo.tasks.ejecutar_generacion_ordenes',
            name='generar-ordenes-cada-1-min',
            schedule_type=Schedule.MINUTES,
            minutes=1,
            repeats=-1,
            next_run=timezone.now(),
        )

        self.stdout.write(self.style.SUCCESS("Schedule creado correctamente"))