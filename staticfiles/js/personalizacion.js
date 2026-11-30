document.addEventListener("DOMContentLoaded", function () {
    const CLAVE_TEMA = "fyag_modo_oscuro";
    const CLAVE_TAMANO = "fyag_tamano_letra";
    const TAMANOS_VALIDOS = ["pequena", "normal", "grande"];

    const html = document.documentElement;
    const toggleOscuro = document.getElementById("toggleModoOscuro");
    const selectTamano = document.getElementById("selectTamanoLetra");
    const btnRestablecer = document.getElementById("btnRestablecerPersonalizacion");

    function aplicarTema(oscuro) {
        const activo = Boolean(oscuro);
        html.classList.toggle("modo-oscuro", activo);
        if (toggleOscuro) toggleOscuro.checked = activo;
    }

    function aplicarTamanoLetra(tamano) {
        const limpio = TAMANOS_VALIDOS.includes(tamano) ? tamano : "normal";
        TAMANOS_VALIDOS.forEach(t => html.classList.remove("letra-" + t));
        html.classList.add("letra-" + limpio);
        if (selectTamano) selectTamano.value = limpio;
    }

    // Por defecto inicia en modo claro ("false") y letra "normal"
    aplicarTema(localStorage.getItem(CLAVE_TEMA) === "true");
    aplicarTamanoLetra(localStorage.getItem(CLAVE_TAMANO) || "normal");

    if (toggleOscuro) {
        toggleOscuro.addEventListener("change", function () {
            localStorage.setItem(CLAVE_TEMA, String(toggleOscuro.checked));
            aplicarTema(toggleOscuro.checked);
        });
    }

    if (selectTamano) {
        selectTamano.addEventListener("change", function () {
            localStorage.setItem(CLAVE_TAMANO, selectTamano.value);
            aplicarTamanoLetra(selectTamano.value);
        });
    }

    if (btnRestablecer) {
        btnRestablecer.addEventListener("click", function () {
            localStorage.setItem(CLAVE_TEMA, "false");
            localStorage.setItem(CLAVE_TAMANO, "normal");
            aplicarTema(false);
            aplicarTamanoLetra("normal");
        });
    }
});