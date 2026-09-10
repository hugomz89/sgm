from django.shortcuts import render, redirect, get_object_or_404
from .models import MatrizGUT,Gravedad,Urgencia,Tendencia,Planaccion,Accion
from .forms import GravedadForm,UrgenciaForm,TendenciaForm,MatrizGUTForm,PlanaccionForm,AccionForm
from django.contrib.auth.decorators import permission_required
from activos.models import Activo
from django.urls import reverse
from django.contrib.auth.decorators import permission_required
from django.contrib import messages
from .forms import ImportExcelForm
from sgm.utils.excel_importer import ExcelImporter1

def gravedad(request):
    gravedades = Gravedad.objects.all().order_by('gravedad')
    return render(request, 'gut/gravedad.html', {'gravedades': gravedades})

def urgencia(request):
    urgencias = Urgencia.objects.all().order_by('urgencia')
    return render(request, 'gut/urgencia.html', {'urgencias': urgencias})

def tendencia(request):
    tendencias = Tendencia.objects.all().order_by('tendencia')
    return render(request, 'gut/tendencia.html', {'tendencias': tendencias})

def matrizgut(request):
    matrizguts = MatrizGUT.objects.all().order_by('activo')
    return render(request, 'gut/matrizgut.html', {'matrizguts': matrizguts})

def accion(request):
    acciones = Accion.objects.all().order_by('accion')
    return render(request, 'gut/accion.html', {'acciones': acciones})

def planaccion(request):
    planacciones = Planaccion.objects.all().order_by('accionplan')
    return render(request, 'gut/planaccion.html', {'planacciones': planacciones})

def add_gravedad(request):
    if request.method == "POST":
        form = GravedadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gravedad')  
    else:
        form = GravedadForm()

    return render(request, 'gut/add_gravedad.html', {'form': form})

def add_urgencia(request):
    if request.method == "POST":
        form = UrgenciaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('urgencia')  
    else:
        form = UrgenciaForm()

    return render(request, 'gut/add_urgencia.html', {'form': form})

def add_tendencia(request):
    if request.method == "POST":
        form = TendenciaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tendencia')  
    else:
        form = TendenciaForm()

    return render(request, 'gut/add_tendencia.html', {'form': form})


def add_matrizgut(request):
    if request.method == "POST":
        form = MatrizGUTForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('matrizgut')  
    else:
        form = MatrizGUTForm()

    return render(request, 'gut/add_matrizgut.html', {'form': form})

def add_accion(request):
    if request.method == "POST":
        form = AccionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accion')  
    else:
        form = AccionForm()

    return render(request, 'gut/add_accion.html', {'form': form})


def add_planaccion(request):
    if request.method == "POST":
        form = PlanaccionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('')  
    else:
        form = AccionForm()

    return render(request, 'gut/add_accion.html', {'form': form})


def ed_gravedad(request, id):
    item = get_object_or_404(Gravedad, id=id)

    if request.method == "POST":
        form = GravedadForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('gravedad')  # Cambia según tu proyecto
    else:
        form = GravedadForm(instance=item)

    return render(request, 'gut/ed_gravedad.html', {'form': form})

def ed_urgencia(request, id):
    item = get_object_or_404(Urgencia, id=id)

    if request.method == "POST":
        form = UrgenciaForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('urgencia')  # Cambia según tu proyecto
    else:
        form = UrgenciaForm(instance=item)

    return render(request, 'gut/ed_urgencia.html', {'form': form})


def ed_tendencia(request, id):
    item = get_object_or_404(Tendencia, id=id)

    if request.method == "POST":
        form = TendenciaForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('tendencia')  
    else:
        form = TendenciaForm(instance=item)

    return render(request, 'gut/ed_tendencia.html', {'form': form})

def ed_accion(request, id):
    item = get_object_or_404(Accion, id=id)

    if request.method == "POST":
        form = AccionForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('accion') 
    else:
        form = AccionForm(instance=item)

    return render(request, 'gut/ed_accion.html', {'form': form})

def ed_planaccion(request, id):
    item = get_object_or_404(Planaccion, id=id)

    if request.method == "POST":
        form = PlanaccionForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('planaccion') 
    else:
        form = PlanaccionForm(instance=item)

    return render(request, 'gut/ed_planaccion.html', {'form': form})


def ed_matrizgut(request, id):
    item = get_object_or_404(MatrizGUT, id=id)

    if request.method == "POST":
        form = MatrizGUTForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('matrizgut')  # Cambia según tu proyecto
    else:
        form = MatrizGUTForm(instance=item)

    return render(request, 'gut/ed_matrizgut.html', {'form': form})


@permission_required("activos.view_activo", raise_exception=True)
def importar_generico(request, model, field_map, preprocessors=None, success_url="/"):

    if request.method == "POST":
        form = ImportExcelForm(request.POST, request.FILES)
        if form.is_valid():
            importer = ExcelImporter1(model, field_map, preprocessors)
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
def importar_gut(request):

    field_map = {
        "fecha": "fecha",
        "gravedad": "gravedad",
        "urgencia": "urgencia",
        "tendencia": "tendencia",
        "activo":"activo",
        "accion":"accion",
        "observaciones":"observaciones"
    }

    preprocessors = {
        "gravedad": lambda v: Gravedad.objects.get_or_create(gravedad=v, defaults={"slug": v})[0],
        "urgencia": lambda v: Urgencia.objects.get_or_create(urgencia=v, defaults={"slug": v})[0],
        "tendencia": lambda v: Tendencia.objects.get_or_create(tendencia=v, defaults={"slug": v})[0] if v else None,
        "activo": lambda v: Activo.objects.get_or_create(codigo=v)[0]
    }




    return importar_generico(
        request,
        model=MatrizGUT,
        field_map=field_map,
        preprocessors=preprocessors,
        success_url=reverse("matrizgut")
    )
