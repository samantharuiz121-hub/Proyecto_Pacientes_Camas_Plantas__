from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Academica.views import listaPacientes, listaCamas, listaPlantas, detallePaciente, detalleCama, detallePlanta, registrarPaciente, registrarPlanta, registrarCama


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', listaPacientes, name='inicio'),
    path('pacientes/', listaPacientes, name='listado_pacientes'),
    path('pacientes/detalle/<str:id>/', detallePaciente, name='detallePaciente'),
    path('pacientes/registrar/', registrarPaciente, name='registrarPaciente'),
    path('camas/', listaCamas, name='listado_camas'),
    path('camas/detalle/<int:id>/', detalleCama, name='detalleCama'),
    path('camas/registrar/', registrarCama, name='registrarCama'),
    path('plantas/', listaPlantas, name='listado_plantas'),
    path('plantas/detalle/<int:id>/', detallePlanta, name='detallePlanta'),
    path('plantas/registrar/', registrarPlanta, name='registrarPlanta'),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
