from django.urls import path
from preventivo import views

urlpatterns = [
    path('', views.preventivo, name='planmp'),
    path('edpreventivo/<int:id>/', views.edpreventivo, name='edpreventivo'),
    path('frecuencia', views.frecuencia, name='frecuencia'),
    path('origen', views.origen, name='origen'),
    path('add_frecuencia', views.add_frecuencia, name='add_frecuencia'),
    path('add_planmp', views.add_planmp, name='add_planmp'),
    path('add_repuestosplanmp', views.add_repuestosplanmp, name='add_repuestosplanmp'),
    path('edrepuestosplanmp/<int:id>/', views.edrepuestosplanmp, name='edrepuestosplanmp'),
    path('add_repuestosplanmp1/<int:id>/', views.add_repuestosplanmp1, name='add_repuestosplanmp1'),
    path('add_origen', views.add_origen, name='add_origen'),
    path('ed_origen/<int:id>/', views.ed_origen, name='ed_origen'),
    #path("ordenesprog/", views.ordenesprog, name="ordenesprog"),  
    path("repuestosplanmp/", views.repuestosplanmp, name="repuestosplanmp"),  
    path("ordenesprog/<int:orden_id>/realizada/", views.marcar_realizada, name="marcar_realizada"),
    path("ordenes/generar/", views.generar_ordenes_manual, name="generar_ordenes_manual"),
]

