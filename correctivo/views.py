from django.shortcuts import render
from correctivo.models import Correctivo,MotivoFalla
from correctivo.forms import CorrectivoForm,MotivoFallaForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import permission_required
def correctivo (request):
    correctivos = Correctivo.objects.all().order_by('-fecha')
    return render(request, 'correctivo/correctivo.html', {'correctivos': correctivos})

@permission_required("mantenimiento.change_correctivo", login_url="listar")
@login_required
def editar_correctivo(request, id):
    item = get_object_or_404(Correctivo, id=id)

    if request.method == "POST":
        form = CorrectivoForm(request.POST, instance=item)
        if form.is_valid():
            correctivo = form.save(commit=False)

            accion = request.POST.get("accion")

            if accion == "resolver":
                correctivo.realizado = True
                correctivo.realizo = request.user  # 👈 usuario que resuelve

            correctivo.save()
            return redirect("listar")

    else:
        form = CorrectivoForm(instance=item)

    return render(request, "correctivo/editar.html", {"form": form})


@permission_required("activos.view_activo", raise_exception=True)
def add_motivofalla(request):
    if request.method == "POST":
        form = MotivoFallaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('motivofalla')  
    else:
        form = MotivoFallaForm()

    return render(request, 'correctivo/add_motivofalla.html', {'form': form})




@permission_required("mantenimiento.change_correctivo", login_url="listar")
@login_required
def editar_motivofalla(request, id):
    item = get_object_or_404(MotivoFalla, id=id)

    if request.method == "POST":
        form = MotivoFallaForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('motivofalla')  # Cambia según tu proyecto

    else:
        form = MotivoFallaForm(instance=item)

    return render(request, "correctivo/editar_motivofalla.html", {"form": form})


def motivofalla (request):
    motivofallas = MotivoFalla.objects.all().order_by('motivo')
    return render(request, 'correctivo/motivofalla.html', {'motivofallas': motivofallas})