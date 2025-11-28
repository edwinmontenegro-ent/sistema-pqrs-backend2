from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PQRSViewSet, TipoPQRSViewSet, EstadoPQRSViewSet, crear_pqrs_web, dashboard_supervisor, dashboard_gestor, custom_login_view
from django.contrib.auth.views import LogoutView

router = DefaultRouter()
router.register(r'solicitudes', PQRSViewSet, basename='solicitudes')
router.register(r'tipos', TipoPQRSViewSet, basename='tipos')
router.register(r'estados', EstadoPQRSViewSet, basename='estados')

urlpatterns = [
    # Login Inteligente
    path('ingresar/', custom_login_view, name='login'),
    path('salir/', LogoutView.as_view(next_page='/api/v1/ingresar/'), name='logout'),

    # Vistas de Roles
    path('radicar/', crear_pqrs_web, name='crear_pqrs_web'),
    path('supervisor/', dashboard_supervisor, name='dashboard_supervisor'),
    path('gestor/', dashboard_gestor, name='dashboard_gestor'), # <--- NUEVA RUTA
    
    path('api/', include(router.urls)),
]
