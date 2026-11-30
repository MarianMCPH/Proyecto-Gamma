from django.core.management.base import BaseCommand

from apps.pwa.models import ActividadChecklist


PROTOCOLOS_POR_SERVICIO = {
    "Mantención": [
        ("Verificar estado de compresor, ruidos y vibraciones anómalas", True, 1),
        ("Revisar presiones de succión y descarga del sistema", True, 2),
        ("Medir temperaturas de cámara / equipo y comparar con set point", True, 3),
        ("Inspeccionar conexiones eléctricas, contactores y protecciones", True, 4),
        ("Verificar limpieza de condensador y drenaje de agua", False, 5),
    ],
    "Climatización": [
        ("Verificar funcionamiento de unidades evaporadora y condensadora", True, 1),
        ("Medir temperatura de inyección y retorno", True, 2),
        ("Revisar filtros de aire y flujo de ventilación", True, 3),
        ("Comprobar termostato, sensores y drenaje", False, 4),
    ],
    "Proyecto eléctrico": [
        ("Verificar tableros, borneras, contactores y protecciones eléctricas", True, 1),
        ("Medir tensión de alimentación, continuidad y puesta a tierra", True, 2),
        ("Revisar canalización, fijaciones y etiquetado de conductores", True, 3),
        ("Comprobar enclavamientos, sensores y operación bajo carga", False, 4),
    ],
    "Garantía": [
        ("Verificar el punto o equipo reportado en la garantía", True, 1),
        ("Confirmar si persiste la falla o síntoma original", True, 2),
        ("Aplicar ajuste, reapriete o corrección correspondiente", True, 3),
        ("Comprobar funcionamiento estable tras la intervención", False, 4),
    ],
    "Emergencia": [
        ("Evaluar riesgo inmediato (cadena de frío, fuga, corte o falla crítica)", True, 1),
        ("Aislar o asegurar el equipo / zona afectada de forma segura", True, 2),
        ("Diagnosticar causa raíz de la falla en terreno", True, 3),
        ("Registrar acción correctiva aplicada o requerimiento de repuesto", True, 4),
    ],
}


class Command(BaseCommand):
    help = "Carga o actualiza las actividades base de checklist según tipo_servicio"

    def handle(self, *args, **options):
        creadas = 0
        for tipo_servicio, items in PROTOCOLOS_POR_SERVICIO.items():
            for descripcion, es_obligatoria, orden in items:
                _, created = ActividadChecklist.objects.get_or_create(
                    tipo_servicio=tipo_servicio,
                    descripcion=descripcion,
                    defaults={
                        "es_obligatoria": es_obligatoria,
                        "orden": orden,
                        "activa": True,
                    },
                )
                if created:
                    creadas += 1

        self.stdout.write(
            self.style.SUCCESS(f"Proceso completado. Actividades nuevas creadas: {creadas}.")
        )