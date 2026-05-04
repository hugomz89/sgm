from django.contrib import admin
from presentacion.models import PreguntasFrecuentes
# Register your models here.
class PreguntasFrecuentesAdmin(admin.ModelAdmin):
 
    list_display = ["pregunta"]

admin.site.register(PreguntasFrecuentes, PreguntasFrecuentesAdmin)