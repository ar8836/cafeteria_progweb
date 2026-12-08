// No dejar escoger fechas que ya pasaron
var ahora = new Date();
var mes = String(ahora.getMonth() + 1).padStart(2, "0");
var dia = String(ahora.getDate()).padStart(2, "0");
var hoy = ahora.getFullYear() + "-" + mes + "-" + dia;
document.getElementById("id_fecha").setAttribute("min", hoy);
