/* =================================================
   Detalle de Obra (técnico): al iniciar la faena intenta registrar la
   ubicación GPS. Si no hay permiso o tarda, inicia igual sin coordenadas.
   ================================================= */

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("form-iniciar-faena");
    if (!form) return;

    const boton = document.getElementById("btn-iniciar");
    let enviando = false;

    form.addEventListener("submit", (e) => {
        if (enviando || !navigator.geolocation) return;
        e.preventDefault();
        enviando = true;
        boton.disabled = true;
        boton.textContent = "Iniciando…";

        const enviar = () => form.submit();
        navigator.geolocation.getCurrentPosition(
            (pos) => {
                document.getElementById("latitud").value = pos.coords.latitude.toFixed(6);
                document.getElementById("longitud").value = pos.coords.longitude.toFixed(6);
                enviar();
            },
            enviar,
            { enableHighAccuracy: true, timeout: 5000, maximumAge: 60000 }
        );
    });
});
