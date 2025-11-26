from django.db import models
from django.conf import settings
from django.db.models.signals import pre_save
from django.dispatch import receiver
from datetime import timedelta
from django.utils import timezone

class TipoPQRS(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)
    plazo_respuesta_dias = models.PositiveIntegerField(default=15)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.plazo_respuesta_dias} días)"

    class Meta:
        verbose_name = "Tipo de PQRS"
        verbose_name_plural = "Tipos de PQRS"

class EstadoPQRS(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)
    
    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Estado"
        verbose_name_plural = "Estados"

class PQRS(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='mis_pqrs')
    tipo = models.ForeignKey(TipoPQRS, on_delete=models.PROTECT)
    estado = models.ForeignKey(EstadoPQRS, on_delete=models.PROTECT)
    asunto = models.CharField(max_length=200)
    descripcion = models.TextField()
    archivo_adjunto = models.FileField(upload_to='adjuntos/%Y/%m/', null=True, blank=True)
    
    fecha_radicado = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    fecha_vencimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"PQRS-{self.id}: {self.asunto}"

    class Meta:
        verbose_name = "Solicitud PQRS"
        verbose_name_plural = "Solicitudes PQRS"
        ordering = ['-fecha_radicado']

# --- CEREBRO: Lógica de Automatización ---
@receiver(pre_save, sender=PQRS)
def calcular_vencimiento(sender, instance, **kwargs):
    """
    Antes de guardar, calcula la fecha de vencimiento sumando
    los días del Tipo de PQRS a la fecha actual.
    """
    if not instance.fecha_vencimiento:
        # Obtenemos los días del tipo seleccionado (ej: 15)
        dias_plazo = instance.tipo.plazo_respuesta_dias
        # Calculamos la fecha: Hoy + Días
        fecha_calculada = timezone.now().date() + timedelta(days=dias_plazo)
        instance.fecha_vencimiento = fecha_calculada
