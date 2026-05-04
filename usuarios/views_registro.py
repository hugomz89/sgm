from django.shortcuts import redirect, render
from usuarios.forms import CreateUserForm


def pagina_registro(request):
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = CreateUserForm()

    return render(request, "usuarios/registro.html", {"form": form})


