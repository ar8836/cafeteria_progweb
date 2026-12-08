// Validaciones sencillas del formulario de pago (el servidor las vuelve a revisar)

var carrito = leerCarrito();
var total = 0;
for (var i = 0; i < carrito.length; i++) {
    total = total + carrito[i].precio * carrito[i].cantidad;
}
document.getElementById("total-pago").textContent = total;

document.getElementById("form-pago").addEventListener("submit", function (evento) {
    var mensaje = "";
    var tarjeta = document.getElementById("id_tarjeta").value.replace(/ /g, "");
    var cvv = document.getElementById("id_cvv").value;

    if (carrito.length == 0) {
        mensaje = "Tu carrito está vacío.";
    } else if (tarjeta.length != 16 || isNaN(tarjeta)) {
        mensaje = "La tarjeta debe tener 16 dígitos.";
    } else if (cvv.length != 3 || isNaN(cvv)) {
        mensaje = "El CVV debe tener 3 dígitos.";
    }

    document.getElementById("error-js").textContent = mensaje;
    if (mensaje != "") {
        evento.preventDefault(); // no se envia el formulario
        return;
    }
    // mandamos el carrito junto con el formulario
    document.getElementById("carrito-json").value = JSON.stringify(carrito);
});
