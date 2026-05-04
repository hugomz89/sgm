from django.apps import AppConfig
import os


class NotificacionesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'notificaciones'


    def ready(self):
        from notificaciones.ia_activos import cargar_activos
        cargar_activos()

    def ready(self):
        import notificaciones.signals