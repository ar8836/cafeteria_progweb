from django.urls import path
from . import views

urlpatterns = [
    path("", views.bienvenida, name="bienvenida"),
    path("menu/", views.menu, name="menu"),
    path("reservacion/", views.reservacion, name="reservacion"),
    path("reservacion/<int:id>/", views.reservacion_ok, name="reservacion_ok"),
    path("pedidos/", views.pedidos, name="pedidos"),
    path("pago/", views.pago, name="pago"),
    path("pedido/<int:id>/", views.pedido_ok, name="pedido_ok"),
]
