from django.urls import path
from repuestos import views
from repuestos.views import BuscarLibro
from repuestos.views import BuscarLibro2

urlpatterns = [
    path('proveedores', views.proveedores, name='proveedores'),
    path('tiporep', views.tiporep, name='tiporep'),
    path('repuesto', views.repuesto, name='repuesto'),
    path('edrepuesto/<int:id>/', views.edrepuesto, name='edrepuesto'),
    path('stock', views.stock, name='stock'),
    path('tienda', views.tienda, name='tienda'),
    path('<int:producto_id>/ver/', views.ver_imagen, name='ver'),
    path('unidades', views.unidades, name='unidades'),
    path('compras', views.compras, name='compras'),
    path('add_proveedor', views.add_proveedor, name='add_proveedor'),
    path('add_unidad', views.add_unidad, name='add_unidad'),
    path('add_tiporep', views.add_tiporep, name='add_tiporep'),
    path('add_repuesto', views.add_repuesto, name='add_repuesto'),
    path('add_stock1/<int:id>/', views.add_stock1, name='add_stock1'),
    path('add_stock2/<int:id>/', views.add_stock2, name='add_stock2'),
    path('add_stock', views.add_stock, name='add_stock'),
    path("usar_ajax", views.para_ajax, name="usar_ajax"),
    path("buscar_libro/", BuscarLibro.as_view(), name="buscar_libro"),
    path("buscar_libro2/", BuscarLibro2.as_view(), name="buscar_libro2"),
    path('repuestos/eliminar/', views.eliminar_repuestos, name='eliminar_repuestos'),
    path('repuestos/pdf/', views.repuestos_pdf, name='repuestos_pdf'),
    path('grafico/data/', views.repuestos_grafico_ajax, name='repuestos_grafico_ajax'), 
    path('indicadores/', views.indicadores_rep, name='indicadores_rep'), 

]