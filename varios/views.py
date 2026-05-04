from django.shortcuts import render,redirect
from varios.models import Turnos
from .forms import TurnosForm
from usuarios.models import Datosusuario
from django.contrib.auth.models import User

def turnos(request):
    turnos = Turnos.objects.all().order_by('turno')
    return render(request, 'varios/turnos.html', {'turnos': turnos})

def add_turno(request):
    if request.method == "POST":
        form = TurnosForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('turnos')  
    else:
        form = TurnosForm()

    return render(request, 'varios/add_turno.html', {'form': form})


def usuarios(request):
    usuarios = User.objects.all().order_by('username')
    return render(request, 'varios/colaboradores.html', {'colaboradores': usuarios})

