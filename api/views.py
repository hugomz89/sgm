from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from notificaciones.models import Notification
from api.serializers import NotificationSerializer
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.models import Token
import json
from django.http import JsonResponse
from .models import WebhookEvent
from django.shortcuts import render

class ChatMessagesAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        before_id = request.GET.get('before_id')

        qs = Notification.objects.exclude(type=Notification.SYSTEM)

        if before_id:
            qs = qs.filter(id__lt=before_id)

        mensajes = qs.order_by('-id')[:20]
        mensajes = reversed(mensajes)

        return Response(NotificationSerializer(mensajes, many=True).data)


class SendMessageAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        mensaje = request.data.get('message')
        imagen = request.FILES.get('image')

        n = Notification.objects.create(
            user=request.user,
            message=mensaje,
            image=imagen
        )

        return Response(NotificationSerializer(n).data, status=201)






@api_view(["POST"])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user is None:
        return Response(
            {"error": "Credenciales inválidas"},
            status=400
        )

    token, created = Token.objects.get_or_create(user=user)

    return Response({
        "token": token.key,
        "username": user.username
    })



from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def webhook_receiver(request):

    if request.method == "POST":

        data = json.loads(request.body)
        message = data.get("message")
        texto=message.replace("\n",  '')
        texto1=texto.replace("\r",  '')
        texto2 = texto1.strip('"')
        event=data.get("event", "Evento")

        WebhookEvent.objects.create(
            event=event,
            payload=texto2
        )

        return JsonResponse({"status": "saved"})

    return JsonResponse({"error": "Invalid request"}, status=400)

def alarmas (request):
    alarmas = WebhookEvent.objects.all().order_by('-created_at')
    return render(request, 'api/alarmas.html', {'alarmas': alarmas})


