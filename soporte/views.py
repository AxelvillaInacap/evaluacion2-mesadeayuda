from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from .models import Solicitud
from .forms import SolicitudForm

def vista_registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Registro exitoso!, Ya has iniciado sesión.')
            return redirect('listar_solicitudes')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

def vista_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('listar_solicitudes')
            else:
                messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

def vista_logout(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('login')

@login_required
def listar_solicitudes(request):
    solicitudes = Solicitud.objects.filter(creador= request.user).order_by('-fecha_actualizacion')
    return render(request, 'soporte/listar_solicitudes.html', {'solicitudes': solicitudes})

@login_required
def crear_solicitud(request):
    if request.method == 'POST':
        form = SolicitudForm(request.POST)
        if form.is_valid():
            solicitud = form.save(commit=False)
            solicitud.creador = request.user
            solicitud.save()
            messages.success(request, 'Solicitud creada exitosamente.')
            return redirect('listar_solicitudes')
    else:
        form = SolicitudForm()
    return render(request, 'soporte/formulario_solicitud.html', {'form': form, 'accion': 'Crear'})

@login_required
def editar_solicitud(request, pk):
    solicitud = get_object_or_404(Solicitud, pk=pk, creador=request.user)
    if request.method == 'POST':
        form = SolicitudForm(request.POST, instance=solicitud)
        if form.is_valid():
            form.save()
            messages.success(request, 'Solicitud actualizada exitosamente.')
            return redirect('listar_solicitudes')
    else:
        form = SolicitudForm(instance=solicitud)
    return render(request, 'soporte/formulario_solicitud.html', {'form': form, 'accion': 'Editar'})

@login_required
def cerrar_solicitud(request, pk):
    solicitud = get_object_or_404(Solicitud, pk=pk, creador=request.user)
    if request.method == 'POST':
        solicitud.estado = 'cerrada'
        solicitud.save()
        messages.info(request, 'Solicitud cerrada exitosamente.')
        return redirect('listar_solicitudes')
    return render(request, 'soporte/confirmar_cierre.html', {'solicitud': solicitud})