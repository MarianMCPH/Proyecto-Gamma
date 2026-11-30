from django.urls import path
from .views import (
    DetalleFaena,
    Formulario,
    Insumos,
    Solicitudes,
    Evidencias,
    FirmaMandante,
    SincronizacionFinal,
    ApiSolicitud,
    ApiCancelarSolicitud,
    ApiEvidencia,
    ApiCerrarFaena,
)

app_name = 'pwa'

urlpatterns = [
    path('detalle/', DetalleFaena.as_view(), name='detalle'),
    path('orden/<int:orden_id>/detalle/', DetalleFaena.as_view(), name='detalle_orden'),
    path('', Formulario.as_view(), name='formulario'),
    path('orden/<int:orden_id>/formulario/', Formulario.as_view(), name='formulario_orden'),
    path('insumos/', Insumos.as_view(), name='insumos'),
    path('orden/<int:orden_id>/insumos/', Insumos.as_view(), name='insumos_orden'),
    path('solicitudes/', Solicitudes.as_view(), name='solicitudes'),
    path('orden/<int:orden_id>/solicitudes/', Solicitudes.as_view(), name='solicitudes_orden'),
    path('evidencias/', Evidencias.as_view(), name='evidencias'),
    path('orden/<int:orden_id>/evidencias/', Evidencias.as_view(), name='evidencias_orden'),
    path('firma/', FirmaMandante.as_view(), name='firma'),
    path('orden/<int:orden_id>/firma/', FirmaMandante.as_view(), name='firma_orden'),
    path('sincronizacion/', SincronizacionFinal.as_view(), name='sincronizacion'),
    path('orden/<int:orden_id>/sincronizacion/', SincronizacionFinal.as_view(), name='sincronizacion_orden'),

    # API de la cola de sincronización offline (static/js/faena_store.js)
    path('api/solicitud/', ApiSolicitud.as_view(), name='api_solicitud'),
    path('api/solicitud/cancelar/', ApiCancelarSolicitud.as_view(), name='api_cancelar_solicitud'),
    path('api/evidencia/', ApiEvidencia.as_view(), name='api_evidencia'),
    path('api/cerrar-faena/', ApiCerrarFaena.as_view(), name='api_cerrar_faena'),
]
