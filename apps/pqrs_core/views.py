from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import PQRS, TipoPQRS, EstadoPQRS
from .serializers import PQRSSerializer, TipoPQRSSerializer, EstadoPQRSSerializer

class TipoPQRSViewSet(viewsets.ReadOnlyModelViewSet):
    """Permite ver los tipos de PQRS (Peticion, Queja...)"""
    queryset = TipoPQRS.objects.filter(activo=True)
    serializer_class = TipoPQRSSerializer
    permission_classes = [AllowAny]

class EstadoPQRSViewSet(viewsets.ReadOnlyModelViewSet):
    """Permite ver los estados posibles"""
    queryset = EstadoPQRS.objects.all()
    serializer_class = EstadoPQRSSerializer
    permission_classes = [AllowAny]

class PQRSViewSet(viewsets.ModelViewSet):
    """CRUD completo para las PQRS"""
    queryset = PQRS.objects.all()
    serializer_class = PQRSSerializer
    permission_classes = [AllowAny]
    
    # Truco para asignar el usuario automaticamente si no enviamos uno
    def perform_create(self, serializer):
        # Si tienes usuario logueado lo usa, si no, usa el admin (ID 1) por defecto para pruebas
        user = self.request.user if self.request.user.is_authenticated else None
        if not user:
            from django.contrib.auth import get_user_model
            user = get_user_model().objects.first() 
        serializer.save(usuario=user)
