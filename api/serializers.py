from rest_framework import serializers
from notificaciones.models import Notification

class NotificationSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Notification
        fields = ["id", "user", "title", "message", "type", "created_at"]
        read_only_fields = ["user", "created_at"]
