from django.db import models

# 4 tablas planas e independientes: cada formulario guarda sus datos tal cual.
# (Django siempre agrega una columna "id" automatica, pero no hay llaves foraneas
# ni relaciones entre las tablas.)


class Cliente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    telefono = models.CharField(max_length=10)
    correo = models.EmailField()
    direccion = models.CharField(max_length=200, blank=True)


class Reservacion(models.Model):
    nombre_cliente = models.CharField(max_length=200)
    fecha = models.DateField()
    hora = models.TimeField()
    personas = models.PositiveSmallIntegerField()
    notas = models.TextField(blank=True)


class Pago(models.Model):
    titular = models.CharField(max_length=100)
    numero_tarjeta = models.CharField(max_length=19)  # guardado enmascarado
    expiracion = models.CharField(max_length=5)
    monto = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.CharField(max_length=20, default="Aprobado")


class Pedido(models.Model):
    nombre_cliente = models.CharField(max_length=200)
    detalle = models.TextField()  # un producto por linea
    direccion_entrega = models.CharField(max_length=200)
    total = models.DecimalField(max_digits=8, decimal_places=2)
