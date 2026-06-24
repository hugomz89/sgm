from django.core.management import call_command

def ejecutar_generacion_ordenes():
    call_command('generar_ordenes')