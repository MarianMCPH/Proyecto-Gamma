document.addEventListener('DOMContentLoaded', function () {
    const contenedorPermisos = document.querySelector('[data-puede-gestionar]');
    if (!contenedorPermisos) return;

    const puedeGestionar = contenedorPermisos.getAttribute('data-puede-gestionar') === 'true';
    if (puedeGestionar) return;

    const selectoresEscritura = [
        '.input-precio-inventario',
        '.btn-editar-material',
        '.btn-eliminar-material',
        '#btnAbrirModalConfirmarKit',
        '#btnConfirmarGuardarKit',
        '#formEditarMaterial button[type="submit"]',
        '#formCrearKit button[type="submit"]',
        '#formEditarKit button[type="submit"]',
        '.form-eliminar-kit button[type="submit"]'
    ];

    selectoresEscritura.forEach(selector => {
        document.querySelectorAll(selector).forEach(el => {
            if (['INPUT', 'SELECT', 'TEXTAREA', 'BUTTON'].includes(el.tagName)) {
                el.disabled = true;
            }
            el.classList.add('disabled');
            el.setAttribute('aria-disabled', 'true');
            el.title = 'Sin permisos para modificar con tu rol actual';
        });
    });

    ['#formEditarMaterial', '#formCrearKit', '#formEditarKit', '.form-eliminar-kit'].forEach(selForm => {
        document.querySelectorAll(selForm).forEach(frm => {
            frm.addEventListener('submit', function (ev) {
                ev.preventDefault();
                ev.stopPropagation();
            }, true);
        });
    });
});