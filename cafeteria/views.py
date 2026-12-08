import json
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ReservacionForm, PagoForm
from .models import Cliente, Reservacion, Pago, Pedido
from .productos import PRODUCTOS, buscar_producto


def bienvenida(request):
    return render(request, "bienvenida.html")


def menu(request):
    return render(request, "menu.html", {"productos": PRODUCTOS})


def reservacion(request):
    if request.method == "POST":
        form = ReservacionForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            # cada tabla recibe sus datos directo del formulario (Supabase)
            Cliente.objects.create(nombres=d["nombres"], apellidos=d["apellidos"],
                                   telefono=d["telefono"], correo=d["correo"])
            r = Reservacion.objects.create(
                nombre_cliente=d["nombres"] + " " + d["apellidos"],
                fecha=d["fecha"], hora=d["hora"], personas=d["personas"], notas=d["notas"],
            )
            return redirect("reservacion_ok", id=r.id)
        # si hay errores se vuelve a mostrar el formulario con lo que escribio el usuario
    else:
        form = ReservacionForm()
    return render(request, "reservacion.html", {"form": form})


def reservacion_ok(request, id):
    r = get_object_or_404(Reservacion, id=id)
    return render(request, "resultado.html", {
        "titulo": "¡Reservación confirmada!",
        "mensaje": f"Gracias {r.nombre_cliente}, tu mesa para {r.personas} persona(s) quedó guardada.",
        "detalles": [
            f"Folio: R-{r.id}",
            f"Fecha: {r.fecha.strftime('%d/%m/%Y')}",
            f"Hora: {r.hora.strftime('%H:%M')}",
        ],
    })


def pedidos(request):
    # Resumen del carrito. Los productos viven en el navegador (localStorage)
    # y se dibujan con carrito.js, aqui solo mostramos la pagina.
    return render(request, "pedidos.html")


def leer_carrito(texto):
    """Convierte el JSON del carrito en una lista de (producto, cantidad).
    Los precios se toman de nuestra lista, no de lo que mande el navegador."""
    try:
        datos = json.loads(texto)
    except (ValueError, TypeError):
        return []
    items = []
    for d in datos:
        try:
            producto = buscar_producto(int(d["id"]))
            cantidad = int(d["cantidad"])
        except (KeyError, ValueError, TypeError):
            continue
        if producto and 1 <= cantidad <= 20:
            items.append((producto, cantidad))
    return items


def pago(request):
    errores_carrito = ""
    if request.method == "POST":
        form = PagoForm(request.POST)
        items = leer_carrito(request.POST.get("carrito", ""))
        if not items:
            errores_carrito = "Tu carrito está vacío. Agrega productos desde el menú."
        elif form.is_valid():
            d = form.cleaned_data
            nombre = d["nombres"] + " " + d["apellidos"]
            total = sum(p["precio"] * c for p, c in items)
            lineas = [f"{c} x {p['nombre']} - ${p['precio'] * c}" for p, c in items]

            # el pago es simulado: si los datos tienen buen formato se aprueba.
            # El numero de tarjeta se guarda enmascarado y el CVV no se guarda.
            Cliente.objects.create(nombres=d["nombres"], apellidos=d["apellidos"],
                                   telefono=d["telefono"], correo=d["correo"],
                                   direccion=d["direccion"])
            Pago.objects.create(titular=d["titular"],
                                numero_tarjeta="**** **** **** " + d["tarjeta"][-4:],
                                expiracion=d["vencimiento"], monto=total, estado="Aprobado")
            pedido = Pedido.objects.create(nombre_cliente=nombre, detalle="\n".join(lineas),
                                           direccion_entrega=d["direccion"], total=total)
            return redirect("pedido_ok", id=pedido.id)
    else:
        form = PagoForm()
    return render(request, "pago.html", {"form": form, "errores_carrito": errores_carrito})


def pedido_ok(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    detalles = pedido.detalle.split("\n")
    detalles.append(f"Total pagado: ${pedido.total}")
    detalles.append(f"Entrega en: {pedido.direccion_entrega}")
    return render(request, "resultado.html", {
        "titulo": "¡Pago exitoso!",
        "mensaje": f"Gracias {pedido.nombre_cliente}, tu pedido #{pedido.id} ya se está preparando.",
        "detalles": detalles,
        "vaciar_carrito": True,
    })
