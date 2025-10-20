from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_solicitudes, name='listar_solicitudes'),

    path('solicitud/crear/', views.crear_solicitud, name='crear_solicitud'),

    path('solicitud/<int:pk>/editar/', views.editar_solicitud, name='editar_solicitud'),

    path('solicitud/<int:pk>/cerrar/', views.cerrar_solicitud, name='cerrar_solicitud'),
]
