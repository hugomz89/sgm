from django.urls import path
from activos import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.activos, name='activos'),
    path('sectores', views.sector, name='sectores'),
    path('celdas', views.celda, name='celdas'),
    path('agrupador', views.agrupador, name='agrupador'),    
    path('agregar', views.agregar, name='agregar'),
    path('ficharepuesto', views.ficharepuesto, name='ficharepuesto'),
    path('agregar_celda', views.agregar_celda, name='agregar_celda'),
    path('agregar_sector', views.agregar_sector, name='agregar_sector'),
    path('add_agrupador', views.add_agrupador, name='add_agrupador'),
    path('add_ficharepuesto', views.add_ficharepuesto, name='add_ficharepuesto'),
    path('editar/<int:id>/', views.editar_item, name='editar'),
    path('<int:id>/ver/', views.ver_imagen, name='ver_activo'),
    path('ed_agrupador/<int:id>/', views.ed_agrupador, name='ed_agrupador'),
    path('ed_celda/<int:id>/', views.ed_celda, name='ed_celda'),
    path('ed_ficharepuesto/<int:id>/', views.ed_ficharepuesto, name='ed_ficharepuesto'),
    path("importar_activos/", views.importar_activos, name="importar_activos"),
    path('activos/eliminar/', views.eliminar_activos, name='eliminar_activos'),
    path('agrupador/eliminar/', views.eliminar_agrupador, name='eliminar_agrupador'),
    path('sectores/eliminar/', views.eliminar_sector, name='eliminar_sector'),
    path('celdas/eliminar/', views.eliminar_celda, name='eliminar_celda'),
    path('ficha/eliminar/', views.eliminar_ficha, name='eliminar_ficha'),
    path('activos/pdf/', views.activos_pdf, name='activos_pdf'),
    path('celdas/pdf/', views.celdas_pdf, name='celdas_pdf'),
    path('sectores/pdf/', views.sectores_pdf, name='sectores_pdf'),
    path('agrupadores/pdf/', views.agrupador_pdf, name='agrupador_pdf'),
    path('ficha/pdf/', views.ficha_pdf, name='ficha_pdf'),    
    path('historial_activos/', views.historial_activos, name='historial_activos'),      
    path('grafico/data/', views.activos_grafico_ajax, name='activos_grafico_ajax'),  
    path('indicadores/', views.indicadores, name='indicadores'), 
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)