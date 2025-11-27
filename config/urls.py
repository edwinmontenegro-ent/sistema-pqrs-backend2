from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Aqui conectamos la API:
    path('api/v1/', include('apps.pqrs_core.urls')),
]
