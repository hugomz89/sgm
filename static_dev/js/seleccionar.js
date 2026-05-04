document.addEventListener('DOMContentLoaded', function () {

  const btnModoSeleccionar = document.getElementById('btnModoSeleccionar');
  const btnConfirmar = document.getElementById('btnConfirmarEliminar');
  const btnImprimir = document.getElementById('btnImprimir');
  const columnasSelect = document.querySelectorAll('.col-select');
  const formImprimir = document.getElementById('formImprimir');

  let modoSeleccion = false;

  function salirModoSeleccion() {
    modoSeleccion = false;

    columnasSelect.forEach(col => {
      col.style.display = 'none';
    });


    document.querySelectorAll('.chk').forEach(chk => chk.checked = false);
  }

  btnModoSeleccionar.addEventListener('click', function (e) {
    e.preventDefault();

    modoSeleccion = !modoSeleccion;

    columnasSelect.forEach(col => {
      col.style.display = modoSeleccion ? '' : 'none';
    });

  
    if (!modoSeleccion) {
      document.querySelectorAll('.chk').forEach(chk => chk.checked = false);
    }
  });

  btnImprimir.addEventListener('click', function (e) {
    e.preventDefault();

    const seleccionados = document.querySelectorAll('.chk:checked');

    if (seleccionados.length === 0) {
      alert('Seleccione al menos un registro.');
      return;
    }

    // cerrar modo selección ANTES de imprimir
    salirModoSeleccion();

    // el submit del formImprimir ya se encarga del PDF
    formImprimir.submit();
  });

});
