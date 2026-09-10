
import json
import google.auth.transport.requests
from google.oauth2 import service_account
from django.conf import settings

SCOPES = ['https://www.googleapis.com/auth/firebase.messaging']

def get_access_token():
    credentials = service_account.Credentials.from_service_account_file(
        settings.FIREBASE_CREDENTIALS,
        scopes=SCOPES
    )

    request = google.auth.transport.requests.Request()
    credentials.refresh(request)

    return credentials.token
