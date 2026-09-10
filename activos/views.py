from django.shortcuts import render, redirect, get_object_or_404
from .models import Activo,Celda,Sector,Agrupador,Ficharepuesto
from .forms import ItemForm,Activo,CeldaForm,SectorForm,AgrupadorForm,FicharepuestoForm
from django.http import Http404
from datetime import datetime
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from itertools import chain
from django.contrib.auth.decorators import login_required
from notificaciones.models import Notification
from django.contrib.auth.decorators import permission_required
from django.contrib import messages
from .forms import ImportExcelForm
from sgm.utils.excel_importer import ExcelImporter
from django.urls import reverse
from django.shortcuts import redirect
from .models import Activo
from reportlab.pdfgen import canvas
from reportlab.lib.styles import ParagraphStyle

@permission_required("activos.view_activo", raise_exception=True)
def activos(request):
    activos = Activo.objects.all().order_by('codigo')

    codigo = request.GET.get('codigo')
    descripcion = request.GET.get('descripcion')
    sector = request.GET.get('sector')
    celda = request.GET.get('celda')
    agrupador = request.GET.get('agrupador')

    if codigo:
        activos = activos.filter(codigo__icontains=codigo)

    if descripcion:
        activos = activos.filter(descripcion__icontains=descripcion)

    if sector:
        activos = activos.filter(sector__sector__icontains=sector)

    if celda:
        activos = activos.filter(celda__celda__icontains=celda)

    if agrupador:
        activos = activos.filter(agrupador__agrupador__icontains=agrupador)

    context = {
        'activos': activos,
        'filtros': {
            'codigo': codigo,
            'descripcion': descripcion,
            'sector': sector,
            'celda': celda,
            'agrupador': agrupador,
        }
    }
    return render(request, 'activos/activos.html',context)


@permission_required("activos.view_activo", raise_exception=True)
def ficharepuesto (request):
    ficharepuestos = Ficharepuesto.objects.all().order_by('activo')

    activo = request.GET.get('activo')
    repuesto = request.GET.get('repuesto')
    cantidad = request.GET.get('cantidad')
    aplicacion = request.GET.get('aplicacion')


    if activo:
        ficharepuestos= ficharepuestos.filter(activo__codigo__icontains=activo)

    if repuesto:
        ficharepuestos= ficharepuestos.filter(repuesto__repuesto__icontains=repuesto)

    if cantidad:
        ficharepuestos = ficharepuestos.filter(cantidad__icontains=cantidad)

    if aplicacion:
        ficharepuestos = ficharepuestos.filter(aplicacion__icontains=cantidad)


    context = {
        'ficharepuestos': ficharepuestos,
        'filtros': {
            'activo': activo,
            'repuesto': repuesto,
            'cantidad': cantidad,
            'aplicacion': aplicacion,
        }
    }




    return render(request, 'activos/ficharepuesto.html', {'ficharepuestos': ficharepuestos})

@permission_required("activos.view_activo", raise_exception=True)
def celda(request):
    celdas = Celda.objects.all().order_by('celda') 

    celda = request.GET.get('celda')

    if celda:
        celdas = celdas.filter(celda__icontains=celda)


    context = {
        'celdas': celdas,
        'filtros': {
            'celda': celda,
        }
    }
    return render(request, 'activos/celdas.html', context)

@permission_required("activos.view_activo", raise_exception=True)
def sector(request):
    sectores = Sector.objects.all().order_by('sector') 
    sector = request.GET.get('sector')

    if sector:
        sectores = sectores.filter(sector__icontains=sector)


    context = {
        'sectores': sectores,
        'filtros': {
            'sector': sector,
        }
    }
    return render(request, 'activos/sectores.html', context)

@permission_required("activos.view_activo", raise_exception=True)
def agrupador(request):
    agrupadores = Agrupador.objects.all().order_by('agrupador') 
    agrupador = request.GET.get('agrupador')

    if agrupador:
        agrupadores = agrupadores.filter(agrupador__icontains=agrupador)


    context = {
        'agrupadores': agrupadores,
        'filtros': {
            'agrupador': agrupador,
        }
    }
    return render(request, 'activos/agrupador.html',context)



@permission_required("activos.view_activo", raise_exception=True)
@login_required
def agregar(request):
    if request.method == "POST":
        form = ItemForm(request.POST,request.FILES)

        if form.is_valid():
            activo = form.save(commit=False)

            # SIEMPRE asignar el usuario ANTES de guardar
            activo.creado_por = request.user
            activo.save()

            # Crear notificación con user GARANTIZADO
            Notification.objects.create(
                user=request.user,
                title="Activo agregado",
                message=f"El activo {activo.codigo} fue agregado correctamente",
                type="MESSAGE",
                read=True
            )

            return redirect("activos")

    else:
        form = ItemForm()

    return render(request, 'activos/agregar.html', {'form': form})







@permission_required("activos.view_activo", raise_exception=True)
def agregar_celda(request):
    if request.method == "POST":
        form = CeldaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('celdas')  
    else:
        form = CeldaForm()

    return render(request, 'activos/agregar_celda.html', {'form': form})

@permission_required("activos.view_activo", raise_exception=True)
def agregar_sector(request):
    if request.method == "POST":
        form = SectorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('sectores')  
    else:
        form = SectorForm()

    return render(request, 'activos/agregar_sector.html', {'form': form})


@permission_required("activos.view_activo", raise_exception=True)
def add_agrupador(request):
    if request.method == "POST":
        form = AgrupadorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('agrupador')  
    else:
        form = AgrupadorForm()

    return render(request, 'activos/add_agrupador.html', {'form': form})

@permission_required("activos.view_activo", raise_exception=True)
def add_ficharepuesto(request):
    if request.method == "POST":
        form = FicharepuestoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ficharepuesto')  
    else:
        form = FicharepuestoForm()

    return render(request, 'activos/add_ficharepuesto.html', {'form': form})

@permission_required("activos.view_activo", raise_exception=True)
def editar_item(request, id):
    item = get_object_or_404(Activo, id=id)

    if request.method == "POST":
        form = ItemForm(request.POST,request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('activos')  # Cambia según tu proyecto
    else:
        form = ItemForm(instance=item)

    return render(request, 'activos/editar.html', {'form': form})


@permission_required("activos.view_activo", raise_exception=True)
def ed_agrupador(request, id):
    item = get_object_or_404(Agrupador, id=id)

    if request.method == "POST":
        form = AgrupadorForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('agrupador')  # Cambia según tu proyecto
    else:
        form = AgrupadorForm(instance=item)

    return render(request, 'activos/ed_agrupador.html', {'form': form})


@permission_required("activos.view_activo", raise_exception=True)
def ed_celda(request, id):
    item = get_object_or_404(Celda, id=id)

    if request.method == "POST":
        form = CeldaForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('celdas')  # Cambia según tu proyecto
    else:
        form = CeldaForm(instance=item)

    return render(request, 'activos/ed_celda.html', {'form': form})



@permission_required("activos.view_activo", raise_exception=True)
def ed_ficharepuesto(request, id):
    item = get_object_or_404(Ficharepuesto, id=id)

    if request.method == "POST":
        form = FicharepuestoForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('ficharepuesto')  # Cambia según tu proyecto
    else:
        form = FicharepuestoForm(instance=item)

    return render(request, 'activos/ed_ficharepuesto.html', {'form': form})


@permission_required("activos.view_activo", raise_exception=True)
def importar_generico(request, model, field_map, preprocessors=None, success_url="/"):

    if request.method == "POST":
        form = ImportExcelForm(request.POST, request.FILES)
        if form.is_valid():
            importer = ExcelImporter(model, field_map, preprocessors)
            created, updated, errors = importer.import_file(request.FILES["archivo"])

            messages.success(request, f"Registros creados: {created}, actualizados: {updated}")

            for error in errors:
                messages.error(request, error)

            return redirect(success_url)
        else:
            print("Fallo")
    else:
        form = ImportExcelForm()

    return render(request, "importar_generico.html", {"form": form})


from django.contrib.auth.decorators import user_passes_test

@user_passes_test(lambda u: u.is_superuser)
@permission_required("activos.view_activo", raise_exception=True)
def importar_activos(request):

    field_map = {
        "codigo": "codigo",
        "descripcion": "descripcion",
        "sector": "sector",
        "celda": "celda",
        "agrupador": "agrupador",
        "estado": "estado",
        "fecha_ini": "fecha_ini",
        "fecha_fin": "fecha_fin",
    }

    preprocessors = {
        "sector": lambda v: Sector.objects.get(nombre=v),
        "celda": lambda v: Celda.objects.get(nombre=v),
        "agrupador": lambda v: Agrupador.objects.get(nombre=v) if v else None,
    }
    preprocessors = {
        "sector": lambda v: Sector.objects.get_or_create(sector=v, defaults={"slug": v})[0],
        "celda": lambda v: Celda.objects.get_or_create(celda=v, defaults={"slug": v})[0],
        "agrupador": lambda v: Agrupador.objects.get_or_create(agrupador=v, defaults={"slug": v})[0] if v else None,
        "codigo": lambda v: Activo.objects.get_or_create(codigo=v)[0]
    }




    return importar_generico(
        request,
        model=Activo,
        field_map=field_map,
        preprocessors=preprocessors,
        success_url=reverse("activos")
    )



@permission_required("activos.view_activo", raise_exception=True)
def eliminar_activos(request):
    if request.method == 'POST':
        ids = request.POST.getlist('seleccionados')
        if ids:
            Activo.objects.filter(id__in=ids).delete()
    return redirect('activos')

@permission_required("activos.view_activo", raise_exception=True)
def eliminar_agrupador(request):
    if request.method == 'POST':
        ids = request.POST.getlist('seleccionados')
        if ids:
            Agrupador.objects.filter(id__in=ids).delete()
    return redirect('agrupador')

@permission_required("activos.view_activo", raise_exception=True)
def eliminar_sector(request):
    if request.method == 'POST':
        ids = request.POST.getlist('seleccionados')
        if ids:
            Sector.objects.filter(id__in=ids).delete()
    return redirect('sectores')

@permission_required("activos.view_activo", raise_exception=True)
def eliminar_celda(request):
    if request.method == 'POST':
        ids = request.POST.getlist('seleccionados')
        if ids:
            Celda.objects.filter(id__in=ids).delete()
    return redirect('celdas')

@permission_required("activos.view_activo", raise_exception=True)
def eliminar_ficha(request):
    if request.method == 'POST':
        ids = request.POST.getlist('seleccionados')
        if ids:
            Ficharepuesto.objects.filter(id__in=ids).delete()
    return redirect('ficharepuesto')

@permission_required("mantenimiento.view_correctivo", raise_exception=True)
def ver_imagen(request, id):
    params={}
    try:
        activo = Activo.objects.get(pk=id)
    except Activo.DoesNotExist:
        raise Http404
    params["activo"] = activo
    
    return render(request, "activos/ver_activo.html", params)



from reportlab.pdfgen import canvas
def add_page_number(canvas, doc):
    page_num = canvas.getPageNumber()
    text = f"Página {page_num}"
    canvas.drawRightString(800, 20, text)

from reportlab.lib.pagesizes import letter, landscape
@permission_required("mantenimiento.view_correctivo", raise_exception=True)
def activos_pdf(request):
    if request.method != 'POST':
        return HttpResponse(status=405)

    ids = request.POST.getlist('seleccionados')

    filas = Activo.objects.filter(id__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="tareas.pdf"'

    doc = SimpleDocTemplate(response,pagesize=landscape(A4))

    styles = getSampleStyleSheet()
    elementos = []
    fecha=datetime.now()
    fecha=fecha.strftime("%d/%m/%Y %H:%M:%S")

    style = ParagraphStyle(
        name="MiEstilo",
        fontName="Helvetica",
        fontSize=12,
        leading=30
    )
    elementos.append(Paragraph("Lista de ACTIVOS", styles['Title']))
    #elementos.append(Paragraph("Fecha: "+str(fecha), styles['Normal']))
    elementos.append(Paragraph("Fecha: "+str(fecha), style))
    elementos.append(Paragraph(" ", styles['Normal']))
    elementos.append(Paragraph(" ", styles['Normal']))

    data = [["Código", "Descripción", "Sector","Celda","Agrupador"]]

    for f in filas:
        data.append([f.codigo, f.descripcion, f.sector,f.celda,f.agrupador])

    tabla = Table(data, repeatRows=1)
    tabla.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONT', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))

    elementos.append(tabla)
    doc.build(elementos,onFirstPage=add_page_number, onLaterPages=add_page_number)

    return response





@permission_required("mantenimiento.view_correctivo", raise_exception=True)
def celdas_pdf(request):
    if request.method != 'POST':
        return HttpResponse(status=405)

    ids = request.POST.getlist('seleccionados')

    tareas = Celda.objects.filter(id__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="tareas.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)

    styles = getSampleStyleSheet()
    elementos = []
    fecha=datetime.now()
    elementos.append(Paragraph("Celdas seleccionadas", styles['Title']))
    elementos.append(Paragraph("Fecha: "+str(fecha), styles['Normal']))
    elementos.append(Paragraph(" ", styles['Normal']))


    data = [["Celda", "Observaciones"]]

    for t in tareas:
        data.append([t.celda, t.comentario])

    tabla = Table(data, repeatRows=1)
    tabla.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONT', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))

    elementos.append(tabla)
    doc.build(elementos)

    return response

@permission_required("activos.view_activo", raise_exception=True)
def agrupador_pdf(request):
    if request.method != 'POST':
        return HttpResponse(status=405)

    ids = request.POST.getlist('seleccionados')

    tareas = Agrupador.objects.filter(id__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="tareas.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elementos = []
    fecha=datetime.now()
    elementos.append(Paragraph("Agrupadores seleccionados", styles['Title']))
    elementos.append(Paragraph("Fecha: "+str(fecha), styles['Normal']))
    elementos.append(Paragraph(" ", styles['Normal']))

    data = [["Agrupador", "Observaciones"]]

    for t in tareas:
        data.append([t.agrupador, t.observaciones])

    tabla = Table(data, repeatRows=1)
    tabla.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONT', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))

    elementos.append(tabla)
    doc.build(elementos)

    return response

@permission_required("activos.view_activo", raise_exception=True)
def sectores_pdf(request):
    if request.method != 'POST':
        return HttpResponse(status=405)

    ids = request.POST.getlist('seleccionados')

    tareas = Sector.objects.filter(id__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="tareas.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elementos = []
    fecha=datetime.now()
    elementos.append(Paragraph("Sectores seleccionadas", styles['Title']))
    elementos.append(Paragraph("Fecha: "+str(fecha), styles['Normal']))
    elementos.append(Paragraph(" ", styles['Normal']))

    data = [["Sector"]]

    for t in tareas:
        data.append([t.sector])

    tabla = Table(data, repeatRows=1)
    tabla.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONT', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))

    elementos.append(tabla)
    doc.build(elementos)

    return response

@permission_required("activos.view_activo", raise_exception=True)
def ficha_pdf(request):
    if request.method != 'POST':
        return HttpResponse(status=405)

    ids = request.POST.getlist('seleccionados')

    tareas = Ficharepuesto.objects.filter(id__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="activos.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elementos = []
    fecha=datetime.now()
    elementos.append(Paragraph("Lista de ACTIVOS", styles['Title']))
    elementos.append(Paragraph("Fecha: "+str(fecha), styles['Normal']))
    elementos.append(Paragraph(" ", styles['Normal']))
    elementos.setFont("Helvetica", 12)

    data = [["Activo","Repuesto","Cantidad","Aplicación"]]

    for t in tareas:
        data.append([t.activo,t.repuesto,t.cantidad,t.aplicacion])

    tabla = Table(data, repeatRows=1)
    tabla.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONT', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))

    elementos.append(tabla)
    doc.build(elementos)

    return response




@permission_required("activos.view_activo", raise_exception=True)
def historial_activos(request):
    registros = []

    for h in Activo.history.all():
        registros.append({
            'fecha': h.history_date,
            'usuario': h.history_user,
            'accion': h.history_type,
            'entidad': 'Activo',
            'detalle': f'{h.codigo}',


        })

    for h in Sector.history.all():
        registros.append({
            'fecha': h.history_date,
            'usuario': h.history_user,
            'accion': h.history_type,
            'entidad': 'Sector',
            'detalle': h.sector,
        })

    registros.sort(key=lambda x: x['fecha'], reverse=True)

    return render(request, 'activos/historial_activos.html', {
        'historial': registros
    })


def indicadores(request):
    return render(request, 'activos/indicadores.html')
from django.http import JsonResponse
from django.db.models import Count
from .models import Activo

def activos_grafico_ajax(request):
    datos = (
        Activo.objects
        .values('estado')
        .annotate(total=Count('id'))
        .order_by('estado')
    )

    labels = [d['estado'] for d in datos]
    values = [d['total'] for d in datos]

    return JsonResponse({
        'labels': labels,
        'values': values
    })