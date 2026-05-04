from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth import authenticate
from django.contrib.auth import login


def pagina_login(request):
    params = {}

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            # Pasar el mensaje de error al template
            params['error_message'] = "Usuario o contraseña incorrectos"
            return render(request, "usuarios/login.html", params)

    return render(request, "usuarios/login.html", params)