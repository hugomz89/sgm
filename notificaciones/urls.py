# notifications/urls.py
from django.urls import path
from .views import poll_notifications,listar,chat_enviar_mensaje,eliminar_notificacion



urlpatterns = [
    path('poll/', poll_notifications, name='poll_notifications'),
    path('listar/', listar, name='listar'),
    path("mensajes/", chat_enviar_mensaje, name="chat_mensajes"),
    path("eliminar/<int:id>/",eliminar_notificacion,name="eliminar_notificacion"
)
]
