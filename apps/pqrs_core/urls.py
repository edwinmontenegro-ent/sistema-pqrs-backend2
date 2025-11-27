from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PQRSViewSet, TipoPQRSViewSet, EstadoPQRSViewSet

# El Router crea las direcciones automaticamente
router = DefaultRouter()
router.register(r'solicitudes', PQRSViewSet, basename='solicitudes')
router.register(r'tipos', TipoPQRSViewSet, basename='tipos')
router.register(r'estados', EstadoPQRSViewSet, basename='estados')

urlpatterns = [
    path('', include(router.urls)),
]
