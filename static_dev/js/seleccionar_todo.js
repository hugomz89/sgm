
document.addEventListener("DOMContentLoaded", function () {

  const btnModoSeleccionar = document.getElementById("btnModoSeleccionar");
  const columnasSeleccion = document.querySelectorAll(".col-select");
  const chkSelectAll = document.getElementById("chkSelectAll");

  // Activar modo selección
  btnModoSeleccionar.addEventListener("click", function (e) {
    e.preventDefault();

    columnasSeleccion.forEach(col => {
      col.style.display = col.style.display === "none" ? "" : "none";
    });
  });

  // Seleccionar / deseleccionar todos
  chkSelectAll.addEventListener("change", function () {
    document.querySelectorAll(".chk").forEach(chk => {
      chk.checked = this.checked;
    });
  });

});

