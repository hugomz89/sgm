from django.urls import path
from rest_framework import routers
from .viewsets import NotificationViewset
from .views import login_api
from .views import webhook_receiver
from api import views

router = routers.SimpleRouter()
router.register('notificaciones', NotificationViewset, basename="notificaciones")

urlpatterns = [
    path("login/", login_api),
    path("webhook/", webhook_receiver, name="webhook"),
    path("alarmas/", views.alarmas, name="alarmas")
]

urlpatterns += router.urls
