from django.urls import path
from programadas import views


urlpatterns = [
    path('ordenesprog', views.ordenprog, name='ordenesprog'),
    path('ordenesparciales', views.ordenparcial, name='ordenesparciales'),
    path('ordenesparciales/<int:id>/', views.ordenparcialid, name='ordenesparcialesid'),
    path('add_ordenparcial/<int:id>/', views.add_ordenparcial, name='add_ordenparcial'),
    path('edordenesprog/<int:id>/', views.edordenesprog, name='edordenesprog'),
    path('add_ordenesprog',views.add_ordenesprog,name='add_ordenesprog'),
    path('ordenescolaborador',views.ordenescolaborador,name='ordenescolaborador'),
    path('verordenescolaborador/<int:id>/<int:id1>/',views.verordenescolaborador,name='verordenescolaborador'),      
    path('verordenescolaborador/<int:id>/',views.verordenescolaborador1,name='verordenescolaborador1')
]