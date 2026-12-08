// Carrito de compras sencillo: se guarda en el navegador con localStorage.
// Cada producto del carrito es un objeto: {id, nombre, precio, cantidad}

function leerCarrito() {
    var guardado = localStorage.getItem("carrito");
    if (guardado) {
        return JSON.parse(guardado);
    }
    return [];
}

function guardarCarrito(carrito) {
    localStorage.setItem("carrito", JSON.stringify(carrito));
    contarCarrito();
}

function vaciarCarrito() {
    localStorage.removeItem("carrito");
    contarCarrito();
}

// pone el numero de productos junto a "Carrito" en la barra
function contarCarrito() {
    var carrito = leerCarrito();
    var total = 0;
    for (var i = 0; i < carrito.length; i++) {
        total = total + carrito[i].cantidad;
    }
    document.getElementById("contador").textContent = total;
}

function agregar(id, nombre, precio) {
    var carrito = leerCarrito();
    var encontrado = false;
    for (var i = 0; i < carrito.length; i++) {
        if (carrito[i].id == id) {
            carrito[i].cantidad = carrito[i].cantidad + 1;
            encontrado = true;
        }
    }
    if (!encontrado) {
        carrito.push({ id: id, nombre: nombre, precio: precio, cantidad: 1 });
    }
    guardarCarrito(carrito);
}

// se llama desde los botones del menu
function agregarDesdeBoton(boton) {
    agregar(boton.dataset.id, boton.dataset.nombre, Number(boton.dataset.precio));
    boton.textContent = "¡Agregado!";
    setTimeout(function () {
        boton.textContent = "Agregar al carrito";
    }, 800);
}

function eliminar(id) {
    var carrito = leerCarrito();
    var nuevo = [];
    for (var i = 0; i < carrito.length; i++) {
        if (carrito[i].id != id) {
            nuevo.push(carrito[i]);
        }
    }
    guardarCarrito(nuevo);
    dibujarCarrito();
}

// dibuja la tabla de la pagina pedidos.html
function dibujarCarrito() {
    var carrito = leerCarrito();
    var cuerpo = document.getElementById("lista-carrito");
    cuerpo.innerHTML = "";
    var total = 0;

    for (var i = 0; i < carrito.length; i++) {
        var p = carrito[i];
        var subtotal = p.precio * p.cantidad;
        total = total + subtotal;

        var fila = document.createElement("tr");
        fila.innerHTML = "<td></td><td>$" + p.precio + "</td><td>" + p.cantidad + "</td><td>$" + subtotal + "</td><td></td>";
        fila.children[0].textContent = p.nombre;

        var boton = document.createElement("button");
        boton.textContent = "Eliminar";
        boton.className = "boton boton-chico";
        boton.setAttribute("onclick", "eliminar(" + Number(p.id) + ")");
        fila.children[4].appendChild(boton);

        cuerpo.appendChild(fila);
    }

    document.getElementById("total-carrito").textContent = total;

    // si no hay productos se oculta la tabla y el boton de confirmar
    var vacio = carrito.length == 0;
    document.getElementById("carrito-vacio").style.display = vacio ? "block" : "none";
    document.getElementById("tabla-carrito").style.display = vacio ? "none" : "table";
    document.getElementById("boton-confirmar").style.display = vacio ? "none" : "inline-block";
}

contarCarrito();
