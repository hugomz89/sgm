from django.shortcuts import render
from tpm.models import Tpm,Insumostpm
# Create your views here.

def tpm(request):
    tpms = Tpm.objects.all().order_by('codigo')
    return render(request, 'tpm/tpm.html', {'tpms': tpms})


def insumo(request):
    insumos = Insumostpm.objects.all().order_by('tpm')
    return render(request, 'tpm/insumos.html', {'insumos': insumos})