import requests
from django.conf import settings
from .models import FCMToken
from .firebase import get_access_token

def enviar_push(user, titulo, mensaje):
    tokens = FCMToken.objects.filter(user=user).values_list('token', flat=True)

    if not tokens:
        return

    url = (
        f"https://fcm.googleapis.com/v1/projects/"
        f"{settings.FIREBASE_PROJECT_ID}/messages:send"
    )

    access_token = get_access_token()

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json; UTF-8",
    }

    for token in tokens:
        payload = {
            "message": {
                "token": token,
                "notification": {
                    "title": titulo,
                    "body": mensaje
                }
            }
        }

        requests.post(url, headers=headers, json=payload)
