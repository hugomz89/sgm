from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from correctivo.models import Correctivo
from notificaciones.models import Notification
from django.contrib.auth.decorators import login_required
from notificaciones.ia_activos import detectar_activo
from datetime import datetime
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.urls import reverse
from .models import FCMToken
from django.utils import timezone
from datetime import timedelta
@login_required
def poll_notifications(request):
    notifs = Notification.objects.filter(
        user=request.user,
        read=False,
        type=Notification.SYSTEM
    ).order_by("created_at")
    print("hola")
    data = [
        {
            "id": n.id,
            "title": n.title,
            "message": n.message
        }
        for n in notifs
    ]



    return JsonResponse(data, safe=False)




@login_required
def listar(request):


    Notification.objects.filter(
        user=request.user,
        read=False,
        type=Notification.SYSTEM
    ).update(read=True)

    before_id = request.GET.get('before_id')

    qs = Notification.objects.exclude(type=Notification.SYSTEM)

    if before_id:
        qs = qs.filter(id__lt=before_id)

    mensajes = list(
        qs.order_by('-id')[:10]   # desde el más reciente
    )

    mensajes.reverse()  # viejos → nuevos

    context = {
        'notificaciones': mensajes,
        'before_id': mensajes[0].id if mensajes else None,
    }

    return render(request, 'notificaciones/listar.html', context)



@login_required
def chat_enviar_mensaje(request):
    if request.method == "POST":
        texto = request.POST.get("message", "").strip()
        print("chau")
        if texto:
            """"""
            #activo, score = detectar_activo(texto)
            activo= detectar_activo(texto)
            correctivo = Correctivo.objects.create(
                activo=activo,
                detalle=texto,
                fecha=datetime.now(),
                emitio=request.user,

            )

            Notification.objects.create(
                user=request.user, 
                title="Nuevo Mensaje",
                message=texto,
                correctivoid=reverse("editar_correctivo", args=[correctivo.id]),
                type=Notification.MESSAGE,
                read=True
            )

    return redirect("listar")





class SaveFCMToken(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        token = request.data.get("token")

        if not token:
            return Response({"error": "token requerido"}, status=400)

        FCMToken.objects.update_or_create(
            user=request.user,
            defaults={'token': token}
        )

        return Response({"status": "ok"})
    



@login_required
def eliminar_notificacion(request, id):
    notificacion = get_object_or_404(
        Notification,
        id=id,
        user=request.user
    )
    limite = timezone.now() - timedelta(minutes=1)

    if notificacion.created_at < limite:
        # No permitir borrar notificaciones antiguas
        return redirect("listar")

    notificacion.delete()
    return redirect("listar")

