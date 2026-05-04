from django.shortcuts import render, redirect, get_object_or_404
from programadas.models import Ordenprog
from .forms import OrdenprogForm


def ordenprog(request):
    ordenesprog = Ordenprog.objects.all().order_by('activo')
    return render(request, 'programadas/ordenesprog.html', {'ordenesprog': ordenesprog})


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