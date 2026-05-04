document.addEventListener('DOMContentLoaded', function () {

  const btnImprimir = document.getElementById('btnImprimir');
  const form = document.getElementById('formImprimir');

  btnImprimir.addEventListener('click', function (e) {
    e.preventDefault();

    const seleccionados = document.querySelectorAll('.chk:checked');

    if (seleccionados.length === 0) {
      alert('Seleccione al menos una tarea.');
      return;
    }

    if (!confirm('¿Confirma la IMPRESIÓN de los elementos seleccionados?')) {
      return;
    }

    // limpiar ids previos
    form.querySelectorAll('input[name="seleccionados"]').forEach(i => i.remove());

    seleccionados.forEach(chk => {
      const input = document.createElement('input');
      input.type = 'hidden';
      input.name = 'seleccionados';
      input.value = chk.value;
      form.appendChild(input);
    });

    form.submit();
  });

});

