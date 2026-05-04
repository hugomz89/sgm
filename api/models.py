# Create your models here.
from django.db import models

class WebhookEvent(models.Model):
    event = models.CharField(max_length=100)
    payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)