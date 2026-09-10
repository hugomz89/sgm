from django.urls import path
from gut import views

urlpatterns = [
    path('gravedad', views.gravedad, name='gravedad'),
    path('urgencia', views.urgencia, name='urgencia'),   
    path('tendencia', views.tendencia, name='tendencia'), 
    path('accion', views.accion, name='accion'),     
    path('planaccion', views.planaccion, name='planaccion'),   
    path('add_urgencia', views.add_urgencia, name='add_urgencia'),  
    path('add_gravedad', views.add_gravedad, name='add_gravedad'), 
    path('add_tendencia', views.add_tendencia, name='add_tendencia'),  
    path('add_accion', views.add_accion, name='add_accion'),  
    path('add_planaccion', views.add_planaccion, name='add_planaccion'),  
    path('matrizgut', views.matrizgut, name='matrizgut'),  
    path('add_matrizgut', views.add_matrizgut, name='add_matrizgut'),  
    path('ed_gravedad/<int:id>/', views.ed_gravedad, name='ed_gravedad'),  
    path('ed_urgencia/<int:id>/', views.ed_urgencia, name='ed_urgencia'),  
    path('ed_tendencia/<int:id>/', views.ed_tendencia, name='ed_tendencia'),  
    path('ed_matrizgut/<int:id>/', views.ed_matrizgut, name='ed_matrizgut'),  
    path('ed_accion/<int:id>/', views.ed_accion, name='ed_accion'),  
    path('ed_planaccion/<int:id>/', views.ed_planaccion, name='ed_planaccion'),  
    path("importar_gut/", views.importar_gut, name="importar_activos"),
]