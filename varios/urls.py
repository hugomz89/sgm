from django.urls import path
from  varios import views

urlpatterns = [
    path('turnos/', views.turnos, name='turnos'),
    path('add_turno/', views.add_turno, name='add_turno'),
    path('colaboradores/',views.usuarios,name='colaboradores')
]