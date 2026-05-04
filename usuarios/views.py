from django.shortcuts import render,redirect
from usuarios.models import RolesUsuarios
from .forms import RolesForm

def roles(request):
    roles = RolesUsuarios.objects.all().order_by('rol')
    return render(request, 'usuarios/roles.html', {'roles': roles})

def add_rol(request):
    if request.method == "POST":
        form = RolesForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('roles')  
    else:
        form = RolesForm()

    return render(request, 'usuarios/add_rol.html', {'form': form})