from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F, Q
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views import View
from django.views.generic import TemplateView

from apps.inventario.models import Material, MovimientoInventario
from apps.obras.models import OrdenTrabajo
from apps.usuarios.models import PerfilUsuario
from apps.usuarios.views import obtener_rol_usuario, tiene_rol_permitido

ROLES_ADMIN_PANEL = {
    "Administrador General",
    "Administrador Auditor",
    "Administrador Gestor",
}


class RolRequeridoMixin(LoginRequiredMixin):
    """Restringe el acceso a vistas según los roles permitidos."""

    roles_permitidos = ROLES_ADMIN_PANEL
    login_url = "core:login"
    redirect_no_autorizado = "core:dashboard"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if not tiene_rol_permitido(request.user, self.roles_permitidos):
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse(
                    {"ok": False, "error": "No tienes permisos para realizar esta acción."},
                    status=403,
                )

            rol_actual = obtener_rol_usuario(request.user)
            messages.error(request, "No tienes permisos para acceder a esa sección.")
            if rol_actual == "tecnico":
                return redirect("obras:itinerario")
            return redirect(self.redirect_no_autorizado)

        return super().dispatch(request, *args, **kwargs)


class InicioEmpresaView(TemplateView):
    template_name = "core/pagina_inicio.html"


class PWALoginView(View):
    template_name = "core/login_pwa.html"

    def get(self, request):
        if request.user.is_authenticated:
            return self.redirigir_segun_rol(request.user)
        return render(request, self.template_name)

    def post(self, request):
        identificador = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        perfil = PerfilUsuario.objects.filter(rut__iexact=identificador).first()
        username_real = perfil.usuario.username if perfil else identificador

        user = authenticate(request, username=username_real, password=password)
        if user:
            login(request, user)
            return self.redirigir_segun_rol(user)

        messages.error(request, "Usuario, RUT o contraseña incorrectos.")
        return render(request, self.template_name)

    def redirigir_segun_rol(self, user):
        rol_clave = obtener_rol_usuario(user)
        if rol_clave in {
            "administrador general",
            "administrador auditor",
            "administrador gestor",
        }:
            return redirect("core:dashboard")
        return redirect("obras:itinerario")


class DashboardView(RolRequeridoMixin, TemplateView):
    template_name = "core/dashboard_adm.html"
    roles_permitidos = ROLES_ADMIN_PANEL

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        hoy = timezone.localdate()

        context["obras_hoy"] = OrdenTrabajo.objects.filter(fecha_programada=hoy).count()
        context["servicios_ejecucion"] = OrdenTrabajo.objects.filter(estado="en_proceso").count()
        context["emergencias_activas"] = OrdenTrabajo.objects.filter(
            estado__in=["programada", "en_proceso"]
        ).filter(
            Q(tipo_servicio__icontains="emergencia")
            | Q(tipo_servicio__icontains="urgente")
            | Q(observacion_auditoria__icontains="urgente")
            | Q(observacion_auditoria__icontains="emergencia")
            | Q(observacion_auditoria__icontains="critica")
            | Q(observacion_auditoria__icontains="crítica")
            | Q(observacion_auditoria__icontains="alta")
        ).count()
        context["finalizados_auditar"] = OrdenTrabajo.objects.filter(estado="pendiente_auditoria").count()

        context["ordenes_activas"] = OrdenTrabajo.objects.filter(
            estado__in=["programada", "en_proceso", "observada"]
        )

        context["alertas_stock"] = Material.objects.filter(stock_actual__lte=F("stock_minimo"))
        context["solicitudes_pendientes"] = MovimientoInventario.objects.filter(estado_validacion="pendiente")
        context["rol_usuario"] = obtener_rol_usuario(self.request.user)

        return context


class PWALogoutView(View):
    def get(self, request):
        logout(request)
        return redirect("core:login")

    def post(self, request):
        logout(request)
        return redirect("core:login")