from rest_framework import serializers
from .models import PQRS, TipoPQRS, EstadoPQRS

class TipoPQRSSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoPQRS
        fields = '__all__'

class EstadoPQRSSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoPQRS
        fields = '__all__'

class PQRSSerializer(serializers.ModelSerializer):
    # Traemos los nombres del tipo y estado para que no salga solo el ID numero
    nombre_tipo = serializers.CharField(source='tipo.nombre', read_only=True)
    nombre_estado = serializers.CharField(source='estado.nombre', read_only=True)

    class Meta:
        model = PQRS
        fields = '__all__'
        read_only_fields = ('fecha_radicado', 'fecha_vencimiento', 'usuario')
