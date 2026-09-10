from django.shortcuts import render, redirect, get_object_or_404
from programadas.models import Ordenprog,OrdenParcial
from preventivo.models import RepuestosPlanMp
from .forms import OrdenprogForm,OrdenParcialForm
from django.shortcuts import get_object_or_404, redirect
from django.http import Http404

def ordenprog(request):
    ordenesprog = Ordenprog.objects.all().order_by('-id')
    return render(request, 'programadas/ordenesprog.html', {'ordenesprog': ordenesprog})

def ordenparcial(request):
    ordenparciales = OrdenParcial.objects.all().order_by('-id')
    return render(request, 'programadas/ordenesparciales.html', {'ordenesparciales': ordenparciales})

def ordenparcialid(request,id):
    print(id)
    ordenparciales = OrdenParcial.objects.filter(idordenprog=id).order_by('-id')
    return render(request, 'programadas/ordenesparciales.html', {'ordenesparciales': ordenparciales})

def edordenesprog(request, id):
    item = get_object_or_404(Ordenprog, id=id)

    if request.method == "POST":
        form = OrdenprogForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('ordenesprog')  # Cambia según tu proyecto
    else:
        form = OrdenprogForm(instance=item)

    return render(request, 'programadas/edordenesprog.html', {'form': form})


def ordenescolaborador(request):
    ordenescolaborador = Ordenprog.objects.filter(realizado=False,responsable=request.user).order_by('-id')
    return render(request, 'programadas/ordenescolaborador.html', {'ordenescolaboradores': ordenescolaborador})

"""
def ed_ordenescolaborador(request, id):
    item = get_object_or_404(Ordenprog, id=id)

    if request.method == "POST":
        form = OrdenprogForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('ordenescolaborador') 
    else:
        form = OrdenprogForm(instance=item)

    return render(request, 'programadas/ed_ordenescolaborador.html', {'form': form})
"""
def verordenescolaborador(request, id,id1=None):
    params={}
    try:
        ordencolab = Ordenprog.objects.get(pk=id)
        repuestosordencolab = None
        if id1 is not None:
            repuestosordencolab = RepuestosPlanMp.objects.filter(idplanmp=id1)

    except Ordenprog.DoesNotExist:
        raise Http404
    params["ordencolab"] = ordencolab
    if id1 is not None:
        params["repuestosordencolab"] = repuestosordencolab
    print(id1)


    
    return render(request, "programadas/verordenescolaborador.html", params)

def verordenescolaborador1(request, id):
    params={}
    try:
        ordencolab = Ordenprog.objects.get(pk=id)

    except Ordenprog.DoesNotExist:
        raise Http404
    params["ordencolab"] = ordencolab

    
    return render(request, "programadas/verordenescolaborador.html", params)


def add_ordenesprog(request):
    if request.method == "POST":
        form = OrdenprogForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.registro = request.user
            obj.save()
            return redirect('ordenesprog')  
    else:
        form = OrdenprogForm()

    return render(request, 'programadas/add_ordenesprog.html', {'form': form})


def add_ordenparcial(request,id=None):
    ordenparcial = get_object_or_404(Ordenprog, pk=id)
    print(ordenparcial.id)
    if request.method == "POST":
        form = OrdenParcialForm(request.POST)
        if form.is_valid():
            orden = form.save(commit=False)
            orden.idordenprog = ordenparcial
            orden.registro = request.user
            orden.save()
            print(ordenparcial.id)
            return redirect('ordenesparcialesid',id=ordenparcial.id)
    else:
        form = OrdenParcialForm()
        

    return render(
        request,
        'programadas/add_ordenparcial.html',
        {
            'form': form,
            'ordencorrect': ordenparcial.id,
        }
    )