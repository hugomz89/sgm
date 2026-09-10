from django.shortcuts import render,redirect
from .models import Proveedor,Tiporep,Repuestos,Unidades,Compras,Stock
from .forms import ProveedorForm,UnidadForm,TipoRepForm,RepuestoForm,SearchLibroForm,StockForm,ComprasForm
from django.http import Http404
from django.db.models import Q
from repuestos.models import Repuestos
from correctivo.models import Correctivo
from programadas.models import Ordenprog
from django.views.generic import View
import json
from django.http import HttpResponse
from django.shortcuts import HttpResponse
from django.http import JsonResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from datetime import datetime
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages

def proveedores(request):
    proveedores = Proveedor.objects.all().order_by('proveedor')
    return render(request, 'repuestos/proveedores.html', {'proveedores': proveedores})

def tiporep(request):
    tiporeps = Tiporep.objects.all().order_by('tipo')
    return render(request, 'repuestos/tiporep.html', {'tiporeps': tiporeps})

def repuesto(request):
    repuestos = Repuestos.objects.all().order_by('codigo')
    return render(request, 'repuestos/repuestos.html', {'repuestos': repuestos})

def edrepuesto(request,id):
    edrepuesto=get_object_or_404(Repuestos,id=id)
    if request.method=="POST":
        form=RepuestoForm(request.POST,request.FILES,instance=edrepuesto)
        if form.is_valid():
            form.save()
            return redirect('repuesto')
    else:
        form=RepuestoForm(instance=edrepuesto)
        
    return render(request,'repuestos/edrepuesto.html',{'form':form})

def tienda(request):
    tienda = Repuestos.objects.all().order_by('codigo')
    return render(request, 'repuestos/tienda.html', {'tiendas': tienda})

def stock(request):
    stocks = Stock.objects.all().order_by('-fecha')
    return render(request, 'repuestos/stock.html', {'stock': stocks})

def unidades(request):
    unidades = Unidades.objects.all().order_by('unidad')
    return render(request, 'repuestos/unidades.html', {'unidades': unidades})

def compras(request):
    compras = Compras.objects.all().order_by('id')
    return render(request, 'repuestos/compras.html', {'compras': compras})

def add_proveedor(request):
    if request.method == "POST":
        form = ProveedorForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('proveedores')  
    else:
        form = ProveedorForm()

    return render(request, 'repuestos/add_proveedor.html', {'form': form})


def add_compra(request):
    if request.method == "POST":
        form = ComprasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('compras')  
    else:
        form = ComprasForm()

    return render(request, 'repuestos/add_compra.html', {'form': form})



def add_stock1(request,id=None):
    ordencorrectivo = get_object_or_404(Correctivo, pk=id)
    print(ordencorrectivo.id)
    if request.method == "POST":
        form = StockForm(request.POST)
        if form.is_valid():
            stock = form.save(commit=False)
            stock.ordencorrect = ordencorrectivo
            stock.usuario = request.user
            stock.save()

            messages.success(request, "El registro se guardó correctamente.")

            return redirect('add_stock1',id=ordencorrectivo.id)
    else:
        form = StockForm()
        

    return render(
        request,
        'repuestos/add_stock.html',
        {
            'form': form,
            'ordencorrect': ordencorrectivo.id,
        }
    )

def add_stock2(request,id=None):
    ordenprogramada = get_object_or_404(Ordenprog, pk=id)
    print(ordenprogramada.id)
    if request.method == "POST":
        form = StockForm(request.POST)
        if form.is_valid():
            stock = form.save(commit=False)
            stock.ordenprog = ordenprogramada
            stock.usuario = request.user
            stock.save()

            return redirect('ordenesprog')
    else:
        form = StockForm()
        

    return render(
        request,
        'repuestos/add_stock.html',
        {
            'form': form,
            'ordencorrect': ordenprogramada.id,
        }
    )

def add_stock(request,id=None):

    if request.method == "POST":
        form = StockForm(request.POST)
        if form.is_valid():
            form.usuario = request.user
            form.save()
            return redirect('stock')  
    else:
        form = StockForm()
        

    return render(
        request,
        'repuestos/add_stock.html',
        {
            'form': form,
        }
    )

def add_unidad(request):
    if request.method == "POST":
        form = UnidadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('unidades')  
    else:
        form = UnidadForm()

    return render(request, 'repuestos/add_unidad.html', {'form': form})

def add_tiporep(request):
    if request.method == "POST":
        form = TipoRepForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tiporep')  
    else:
        form = TipoRepForm()

    return render(request, 'repuestos/add_tiporep.html', {'form': form})


def add_repuesto(request):
    if request.method == "POST":
        form = RepuestoForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('repuesto')  
    else:
        form = RepuestoForm()

    return render(request, 'repuestos/add_repuesto.html', {'form': form})

def ver_imagen(request, producto_id):
    params={}
    try:
        repuesto = Repuestos.objects.get(pk=producto_id)
    except Repuestos.DoesNotExist:
        raise Http404
    params["repuesto"] = repuesto
    
    return render(request, "repuestos/ver_repuesto.html", params)


def para_ajax(request):
    params={}
    search=SearchLibroForm()
    params['search']=search
    return render(request, 'repuestos/ver_ajax.html', params)

class BuscarLibro(View):

    def is_ajax(self, request):
        return request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest'

    def get(self, request):
        if self.is_ajax(request=request):

            palabra=request.GET.get('term', '')
            print(palabra)
            libro=Repuestos.objects.filter(codigo__icontains=palabra)
            result=[]
            for an in libro:
                data={}
                data['label']=an.codigo
                result.append(data)
            data_json=json.dumps(result)
        else:
            data_json="fallo"
        mimetype="application/json"
        return HttpResponse(data_json, mimetype)



class BuscarLibro2(View):

    def is_ajax(self, request):
        return request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest'

    def get(self, request):
        if self.is_ajax(request=request):
            q = request.GET['valor']
            libro = Repuestos.objects.filter(codigo__icontains=q)
            results = []
            for rec in libro:
                print(rec.codigo)
                print(rec.estado)

                data = {}
                data['codigo'] = rec.codigo
                data['aplicacion'] = rec.aplicacion
                results.append(data)
            data_json = json.dumps(results)

        else:
            data_json = "fallo"
        mimetype = "application/json"
        return HttpResponse(data_json, mimetype)
    

def eliminar_repuestos(request):
    if request.method == 'POST':
        ids = request.POST.getlist('seleccionados')
        if ids:
            Repuestos.objects.filter(id__in=ids).delete()
    return redirect('repuestos')

def repuestos_pdf(request):
    if request.method != 'POST':
        return HttpResponse(status=405)

    ids = request.POST.getlist('seleccionados')

    tareas = Repuestos.objects.filter(id__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="tareas.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elementos = []
    fecha=datetime.now()
    elementos.append(Paragraph("Listado de repuestos", styles['Title']))
    elementos.append(Paragraph("Fecha: "+str(fecha), styles['Normal']))
    elementos.append(Paragraph(" ", styles['Normal']))

    data = [["Código", "Tipo", "Descripción"]]

    for t in tareas:
        data.append([t.codigo, t.tipo, t.descripcion])

    tabla = Table(data, repeatRows=1)
    tabla.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONT', (0,0), (-1,0), 'Helvetica-Bold'),
    ]))

    elementos.append(tabla)
    doc.build(elementos)

    return response


def indicadores_rep(request):
    return render(request, 'repuestos/indicadores_rep.html')



from django.http import JsonResponse
from django.db.models import Count
from .models import Repuestos

def repuestos_grafico_ajax(request):
    datos = (
        Repuestos.objects
        .values('tipo__tipo')
        .annotate(total=Count('id'))
        .order_by('tipo__tipo')
    )

    labels = [d['tipo__tipo'] for d in datos]
    values = [d['total'] for d in datos]

    return JsonResponse({
        'labels': labels,
        'values': values
    })


def ed_stock(request, id):
    item = get_object_or_404(Stock, id=id)

    if request.method == "POST":
        form = StockForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('stock')  # Cambia según tu proyecto
    else:
        form = StockForm(instance=item)

    return render(request, 'repuestos/ed_stock.html', {'form': form})

def edtiporep(request, id):
    item = get_object_or_404(Tiporep, id=id)

    if request.method == "POST":
        form = TipoRepForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('tiporep')  # Cambia según tu proyecto
    else:
        form =  TipoRepForm(instance=item)

    return render(request, 'repuestos/edtiporep.html', {'form': form})

def edcompras(request, id):
    item = get_object_or_404(ComprasForm, id=id)

    if request.method == "POST":
        form = ComprasForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('compras')  # Cambia según tu proyecto
    else:
        form =  ComprasForm(instance=item)

    return render(request, 'repuestos/edcompras.html', {'form': form})

def edproveedor(request, id):
    item = get_object_or_404(Proveedor, id=id)

    if request.method == "POST":
        form = ProveedorForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('proveedores')  
    else:
        form =  ProveedorForm(instance=item)

    return render(request, 'repuestos/edproveedor.html', {'form': form})