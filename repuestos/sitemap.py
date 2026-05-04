from django.contrib import sitemaps 
from repuestos.models import Repuestos
from django.urls import reverse 

class RepuestosSitemap(sitemaps.Sitemap): 
        priority = 0.9 
        changefreq = 'monthly'

        def items(self):
            return Repuestos.objects.filter(estado='Publicado')
        
class TiendaViewSitemap(sitemaps.Sitemap): 
        priority = 0.9 
        changefreq = 'daily'

        def items(self): 
            return ['tienda',] 
        def location(self, item): 
            return reverse(item) 