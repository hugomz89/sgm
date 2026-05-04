document.addEventListener('DOMContentLoaded', function () {

  const btnConfirmar = document.getElementById('btnConfirmarEliminar');
  const form = document.getElementById('formEliminar');

  btnConfirmar.addEventListener('click', function (e) {
    e.preventDefault();

    const seleccionados = document.querySelectorAll('.chk:checked');

    if (seleccionados.length === 0) {
      alert('Debe seleccionar al menos un elemento.');
      return;
    }

    if (!confirm('¿Confirma la eliminación de los elementos seleccionados?')) {
      return;
    }

    // Eliminar inputs previos (sin tocar el CSRF)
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
