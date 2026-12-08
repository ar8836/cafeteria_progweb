from django.contrib import admin
from .models import Reservacion, Pedido, ItemPedido

admin.site.register(Reservacion)
admin.site.register(Pedido)
admin.site.register(ItemPedido)
