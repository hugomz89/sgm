from django.urls import path
from correctivo import views

urlpatterns = [
    path('', views.correctivo, name='correctivo'),
    path('editar/<int:id>/', views.editar_correctivo, name='editar_correctivo'),
    path('motivofalla/',views.motivofalla,name='motivofalla'),
    path('add_motivofalla/',views.add_motivofalla,name='add_motivofalla'),
    path('editar_motivofalla/<int:id>/',views.editar_motivofalla,name='editar_motivofalla')
]