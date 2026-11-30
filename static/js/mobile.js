/* =================================================
   Lógica Interactiva - PWA Móvil FYAG (Unificada)
   ================================================= */

function mostrarModalMovil(titulo, mensaje, esConfirmacion = false, callbackAceptar = null) {
    const modalExistente = document.getElementById("pwa-custom-modal");
    if (modalExistente) modalExistente.remove();

    const overlay = document.createElement("div");
    overlay.id = "pwa-custom-modal";
    overlay.style.cssText = `
        position: fixed; top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(0, 0, 0, 0.6); display: flex;
        align-items: center; justify-content: center; z-index: 9999; padding: 16px;
        box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif;
    `;

    const contenido = document.createElement("div");
    contenido.style.cssText = `
        background-color: #ffffff; border-radius: 16px; padding: 24px 20px;
        width: 100%; max-width: 340px; text-align: center;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    `;

    contenido.innerHTML = `
        <h4 style="margin: 0 0 10px 0; font-size: 18px; color: #2e3252; font-weight: 700;">${titulo}</h4>
        <p style="margin: 0 0 20px 0; font-size: 14px; color: #6b7280; line-height: 1.4;">${mensaje}</p>
        <div style="display: flex; gap: 10px; justify-content: center;">
            ${esConfirmacion ? `<button id="pwa-modal-cancel" style="flex: 1; min-height: 44px; background-color: #f3f4f6; color: #374151; border: none; border-radius: 8px; font-weight: 600; cursor: pointer;">Cancelar</button>` : ""}
            <button id="pwa-modal-ok" style="flex: 1; min-height: 44px; background-color: #3b3f68; color: #ffffff; border: none; border-radius: 8px; font-weight: 600; cursor: pointer;">Aceptar</button>
        </div>
    `;

    overlay.appendChild(contenido);
    document.body.appendChild(overlay);

    document.getElementById("pwa-modal-ok").onclick = function () {
        overlay.remove();
        if (callbackAceptar) callbackAceptar();
    };

    if (esConfirmacion) {
        document.getElementById("pwa-modal-cancel").onclick = function () {
            overlay.remove();
        };
    }
}

document.addEventListener("DOMContentLoaded", function () {
    // 1. Validación de login móvil si existe formulario
    const pwaLoginForm = document.getElementById("pwaLoginForm");
    if (pwaLoginForm) {
        pwaLoginForm.addEventListener("submit", function (e) {
            const userInput = document.getElementById("pwaUser")?.value.trim() || "";
            const passInput = document.getElementById("pwaPass")?.value.trim() || "";

            if (userInput === "" || passInput === "") {
                e.preventDefault();
                mostrarModalMovil(
                    "Acceso Denegado",
                    "Por favor, ingrese sus credenciales para acceder al portal de terreno."
                );
            }
        });
    }

    // 2. Detector de estado de red (Online / Offline)
    function actualizarEstadoConexion() {
        const badge = document.getElementById("network-status-badge");
        const icon = document.getElementById("network-icon");
        const text = document.getElementById("network-text");

        if (!badge || !icon || !text) return;

        if (navigator.onLine) {
            badge.className = "badge bg-success text-white px-2 py-1 online-badge";
            icon.className = "bi bi-circle-fill me-1";
            text.textContent = "En línea";
        } else {
            badge.className = "badge bg-warning text-dark px-2 py-1 online-badge";
            icon.className = "bi bi-wifi-off me-1";
            text.textContent = "Sin conexión (Offline)";
        }
    }

    window.addEventListener("online", actualizarEstadoConexion);
    window.addEventListener("offline", actualizarEstadoConexion);
    actualizarEstadoConexion();

    // 3. Confirmación para cerrar sesión por POST
    const btnLogout = document.getElementById("logout-btn");
    if (btnLogout) {
        btnLogout.addEventListener("click", function (e) {
            e.preventDefault();
            const formLogout = btnLogout.closest("form");

            mostrarModalMovil(
                "Cerrar Sesión",
                "¿Desea cerrar sesión en la aplicación móvil?",
                true,
                function () {
                    if (formLogout) {
                        formLogout.submit();
                    } else if (btnLogout.href) {
                        window.location.href = btnLogout.href;
                    }
                }
            );
        });
    }

    // 4. Registro del Service Worker
    if ("serviceWorker" in navigator) {
        navigator.serviceWorker
            .register("/static/js/sw.js")
            .catch((err) => console.log("Error SW:", err));
    }
});