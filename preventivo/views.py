from django.shortcuts import render, redirect, get_object_or_404
from .models import Frecuencia,Preventivo,Ordenplanmp,RepuestosPlanMp
from .forms import FrecuenciaForm,PreventivoForm,OrigenForm,OrdenplanmpForm,RepuestosplanmpForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import  Activo,Origen
from preventivo.services import generar_ordenes
from django.contrib import messages


def frecuencia(request):
    frecuencias = Frecuencia.objects.all().order_by('frecuencia')
    return render(request, 'preventivo/frecuencia.html', {'frecuencias': frecuencias})


def preventivo(request):
    preventivos = Preventivo.objects.all().order_by('activo')
    return render(request, 'preventivo/planmp.html', {'preventivos': preventivos})


def edpreventivo(request, id):
    item = get_object_or_404(Preventivo, id=id)

    if request.method == "POST":
        form = PreventivoForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('planmp') 
    else:
        form =  PreventivoForm(instance=item)

    return render(request, 'preventivo/edpreventivo.html', {'form': form})

def edrepuestosplanmp(request, id):
    item = get_object_or_404(RepuestosPlanMp, id=id)

    if request.method == "POST":
        form = RepuestosplanmpForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('repuestosplanmp') 
    else:
        form =  RepuestosplanmpForm(instance=item)

    return render(request, 'preventivo/edrepuestosplanmp.html', {'form': form})

def origen(request):
    origenes = Origen.objects.all().order_by('origen')
    return render(request, 'ot/origen.html', {'origenes': origenes})

def repuestosplanmp(request):
    repuestosplanmp = RepuestosPlanMp.objects.all().order_by('idplanmp')
    return render(request, 'preventivo/repuestosplanmp.html', {'repuestosplanmps': repuestosplanmp})

def add_frecuencia(request):
    if request.method == "POST":
        form = FrecuenciaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('frecuencia')  
    else:
        form = FrecuenciaForm()

    return render(request, 'preventivo/add_frecuencia.html', {'form': form})

def add_origen(request):
    if request.method == "POST":
        form = OrigenForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('origen')  
    else:
        form = OrigenForm()

    return render(request, 'ot/add_origen.html', {'form': form})



def add_planmp(request):
    if request.method == "POST":
        form = PreventivoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('planmp')  
    else:
        form = PreventivoForm()

    return render(request, 'preventivo/add_planmp.html', {'form': form})

def add_repuestosplanmp1(request,id=None):
    itemplanmp = get_object_or_404(Preventivo, pk=id)
    print(itemplanmp.id)
    if request.method == "POST":
        form = RepuestosplanmpForm(request.POST)
        if form.is_valid():
            repuesto = form.save(commit=False)
            repuesto.idplanmp = itemplanmp
            repuesto.save()

            messages.success(request, "El registro se guardó correctamente.")

            return redirect('add_repuestosplanmp1',id=itemplanmp.id)  
    else:
        form =  RepuestosplanmpForm()

    return render(
        request,
        'preventivo/add_repuestosplanmp.html',
        {
            'form': form,
            'idplanmp': itemplanmp.id,
        }
    )

def add_repuestosplanmp(request):
    if request.method == "POST":
        form = RepuestosplanmpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('repuestosplanmp')  
    else:
        form =  RepuestosplanmpForm()

    return render(request, 'preventivo/add_repuestosplanmp.html', {'form': form})



def marcar_realizada(request, orden_id):
    orden = get_object_or_404(Ordenplanmp, id=orden_id)
    orden.realizado = True
    orden.save()
    return redirect("ordenesmp")

def generar_ordenes_manual(request):
    resultados = generar_ordenes()
    request.session["resultados"] = resultados
    return redirect("ordenesprog")

def ordenesprog(request):
    activo_id = request.GET.get("activo", None)

    if activo_id:
        ordenes = Ordenplanmp.objects.filter(activo_id=activo_id).order_by('-fecha_generada')
    else:
        ordenes = Ordenplanmp.objects.all().order_by('-fecha_generada')

    activos = Activo.objects.all()

    return render(request, "preventivo/ordenplanmp.html", {
        "ordenes": ordenes,
        "activos": activos,
        "activo_id": activo_id
    })

def ed_origen(request, id):
    item = get_object_or_404(Origen, id=id)

    if request.method == "POST":
        form = OrigenForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('origen')  # Cambia según tu proyecto
    else:
        form = OrigenForm(instance=item)

    return render(request, 'ot/ed_origen.html', {'form': form})