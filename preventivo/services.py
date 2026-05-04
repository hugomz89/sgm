from django.utils import timezone
from preventivo.models import Preventivo, Ordenplanmp

def generar_ordenes():
    hoy = timezone.now().date()

    preventivos = Preventivo.objects.filter(vigente=True)

    resultados = []  # para mostrar en pantalla

    for p in preventivos:
        ultima = Ordenplanmp.objects.filter(orden=p).order_by('-fecha_generada').first()

        if not ultima:
            Ordenplanmp.objects.create(
                orden=p,
                activo=p.activo,
                tarea=p.tarea,
                descripcion=p.descripcion
            )
            resultados.append(f"CREADA primera orden para {p.activo} - {p.tarea}")
            continue

        dias = (hoy - ultima.fecha_generada).days

        if dias >= 7:
            Ordenplanmp.objects.create(
                orden=p,
                activo=p.activo,
                tarea=p.tarea,
                descripcion=p.descripcion
            )
            resultados.append(f"CREADA nueva orden para {p.activo} - {p.tarea} (última hace {dias} días)")
        else:
            resultados.append(f"NO se creó orden para {p.activo} - {p.tarea} (última hace {dias} días)")

    return resultados
