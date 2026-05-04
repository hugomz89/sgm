from django.urls import path
from programadas import views


urlpatterns = [
    path('ordenesprog', views.ordenprog, name='ordenesprog'),
    path('add_ordenesprog',views.add_ordenesprog,name='add_ordenesprog')

]