from django.db import models


class Reservacion(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=10)
    fecha = models.DateField()
    hora = models.TimeField()
    personas = models.PositiveSmallIntegerField()
    comentarios = models.TextField(blank=True)
    creada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.fecha} {self.hora}"


class Pedido(models.Model):
    # datos del usuario
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=10)
    # datos de pago (solo guardamos los ultimos 4 digitos, nunca la tarjeta completa)
    titular = models.CharField(max_length=100)
    tarjeta_ultimos4 = models.CharField(max_length=4)
    # datos del pedido
    total = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.CharField(max_length=20, default="Pagado")
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido {self.id} - {self.nombre}"


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="items")
    producto = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    cantidad = models.PositiveSmallIntegerField()

    def subtotal(self):
        return self.precio * self.cantidad

    def __str__(self):
        return f"{self.cantidad} x {self.producto}"
