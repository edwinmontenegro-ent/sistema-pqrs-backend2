from django.contrib import admin
from .models import PQRS, TipoPQRS, EstadoPQRS

@admin.register(TipoPQRS)
class TipoPQRSAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'plazo_respuesta_dias', 'activo')
    search_fields = ('nombre',)

@admin.register(EstadoPQRS)
class EstadoPQRSAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')

@admin.register(PQRS)
class PQRSAdmin(admin.ModelAdmin):
    list_display = ('id', 'asunto', 'usuario', 'tipo', 'estado', 'fecha_radicado')
    list_filter = ('estado', 'tipo', 'fecha_radicado')
    search_fields = ('asunto', 'usuario__username')
