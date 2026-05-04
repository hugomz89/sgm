from django.apps import AppConfig


class CorrectivoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'correctivo'


    def ready(self):
        import correctivo.signals