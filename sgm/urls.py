"""
URL configuration for sgm project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf.urls.static import static
from django.conf import settings
from rest_framework.authtoken.views import obtain_auth_token
from django.contrib.sitemaps.views import sitemap
from repuestos.sitemap import RepuestosSitemap,TiendaViewSitemap
from rest_framework.authtoken.views import ObtainAuthToken

sitemaps = {

    'tienda': TiendaViewSitemap,
    'repuesto':RepuestosSitemap,
     
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('home.urls')),
    path('activos/',include('activos.urls')),
    path('repuestos/',include('repuestos.urls')),
    path('preventivo/',include('preventivo.urls')),
    path('usuarios/',include('usuarios.urls')),
    path('contacto/',include('contacto.urls')),
    path('captcha/',include('captcha.urls')),
    path('varios/',include('varios.urls')),
    path('gut/',include('gut.urls')),
    path('notificaciones/', include('notificaciones.urls')),
    path('correctivo/', include('correctivo.urls')),
    path('programadas/',include('programadas.urls')),
    path('tpm/',include('tpm.urls')),
    path('presentacion/',include('presentacion.urls')),
    path('api/',include('api.urls')),
    path('api/login/', ObtainAuthToken.as_view()),
    path('ckeditor/', include('ckeditor_uploader.urls')), 
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


