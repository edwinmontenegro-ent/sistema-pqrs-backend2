from django.shortcuts import render, redirect
from django.contrib import messages
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import PQRS, TipoPQRS, EstadoPQRS
from .serializers import PQRSSerializer, TipoPQRSSerializer, EstadoPQRSSerializer
from .forms import PQRSForm
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import Count

# --- VISTAS PARA PAGINA WEB (HTML) ---
def crear_pqrs_web(request):
    # ... (El código de esta vista sigue igual, lo omito para ahorrar espacio) ...
    if request.method == 'POST':
        form = PQRSForm(request.POST)
        if form.is_valid():
            pqrs = form.save(commit=False)
            User = get_user_model()
            usuario_defecto = User.objects.first()
            if usuario_defecto:
                pqrs.usuario = usuario_defecto
            else:
                messages.error(request, "Error del sistema: No hay usuarios configurados.")
                return redirect('crear_pqrs_web')
            estado_inicial = EstadoPQRS.objects.first()
            if estado_inicial:
                pqrs.estado = estado_inicial
            else:
                 messages.error(request, "Error del sistema: No hay estados configurados.")
                 return redirect('crear_pqrs_web')
            pqrs.save()
            messages.success(request, f'¡Su solicitud ha sido radicada correctamente!')
            return redirect('crear_pqrs_web')
    else:
        form = PQRSForm()
    return render(request, 'pqrs_core/crear_pqrs.html', {'form': form})

# --- VISTA DEL SUPERVISOR (ACTUALIZADA) ---
@login_required
def dashboard_supervisor(request):
    # 1. Obtener todas las PQRS
    lista_pqrs = PQRS.objects.all().order_by('-fecha_radicado')
    
    # 2. Calcular estadisticas de PQRS
    total_pqrs = lista_pqrs.count()
    # Asumimos ID 1=Radicado, y que 'Cerrado' está en el nombre del estado
    pendientes = lista_pqrs.filter(estado_id=1).count() 
    cerradas = lista_pqrs.filter(estado__nombre__icontains='Cerrado').count()

    # 3. --- NUEVO: Contar Gestores ---
    User = get_user_model()
    # Cuenta usuarios que pertenezcan al grupo 'Gestores'
    total_gestores = User.objects.filter(groups__name='Gestores').count()

    context = {
        'lista_pqrs': lista_pqrs,
        'total_pqrs': total_pqrs,
        'pendientes': pendientes,
        'cerradas': cerradas,
        'total_gestores': total_gestores, # Pasamos el nuevo dato a la plantilla
    }
    return render(request, 'pqrs_core/dashboard_supervisor.html', context)

# --- VISTAS DE LA API (Sin cambios) ---
class TipoPQRSViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TipoPQRS.objects.filter(activo=True)
    serializer_class = TipoPQRSSerializer
    permission_classes = [AllowAny]

class EstadoPQRSViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = EstadoPQRS.objects.all()
    serializer_class = EstadoPQRSSerializer
    permission_classes = [AllowAny]

class PQRSViewSet(viewsets.ModelViewSet):
    queryset = PQRS.objects.all()
    serializer_class = PQRSSerializer
    permission_classes = [AllowAny]
    
    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        if not user:
            User = get_user_model()
            user = User.objects.first() 
        serializer.save(usuario=user)

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate

# --- NUEVO: Login Inteligente ---

# --- VISTA DEL GESTOR (NUEVA) ---
@login_required
def dashboard_gestor(request):
    # El gestor solo ve lo que NO esta cerrado (Radicado, En Gestion, etc)
    # Excluimos lo que contenga la palabra "Cerrado"
    lista_pendientes = PQRS.objects.exclude(estado__nombre__icontains='Cerrado').order_by('fecha_radicado')
    
    total = lista_pendientes.count()
    
    return render(request, 'pqrs_core/dashboard_gestor.html', {
        'lista_pendientes': lista_pendientes,
        'total_pendientes': total
    })

def custom_login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        rol_destino = request.POST.get('target_role', 'cliente')

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            # --- DIRECCIONAMIENTO INTELIGENTE ---
            if rol_destino == 'admin':
                return redirect('/admin/')
            elif rol_destino == 'supervisor':
                return redirect('dashboard_supervisor')
            elif rol_destino == 'gestor':
                return redirect('dashboard_gestor') # <--- AQUI ESTA EL CAMBIO
            else:
                return redirect('crear_pqrs_web')
    else:
        form = AuthenticationForm()

    return render(request, 'pqrs_core/login_cliente.html', {'form': form})
