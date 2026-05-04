from rest_framework import viewsets
from notificaciones.models import Notification
from mensajes.models import Mensaje
from .serializers import NotificationSerializer
from rest_framework.permissions import IsAuthenticated

class NotificationViewset(viewsets.ModelViewSet):
    queryset = Notification.objects.exclude(type=Notification.SYSTEM)
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)