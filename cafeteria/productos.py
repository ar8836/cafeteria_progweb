# Lista de productos del menu.
# Es una lista normal de Python (sin base de datos) para que sea facil de editar.
# "imagen" puede ser un archivo de static/img o un link de internet.

PRODUCTOS = [
    {
        "id": 1,
        "nombre": "Citrus Americano",
        "precio": 55,
        "imagen": "img/citrus.png",
        "ingredientes": ["Jugo de naranja", "Jugo de limón", "Agua mineral", "Jarabe simple", "Hielo"],
    },
    {
        "id": 2,
        "nombre": "Strawberry Coffee Latte",
        "precio": 65,
        "imagen": "https://i.pinimg.com/736x/e5/93/40/e593401760a4133892a00e8053666803.jpg",
        "ingredientes": ["Fresas", "Espresso", "Leche", "Puré de fresa", "Hielo"],
    },
    {
        "id": 3,
        "nombre": "Brown Sugar Milk Tea",
        "precio": 60,
        "imagen": "https://i.pinimg.com/736x/2f/f5/a4/2ff5a40654fe8431d0d8813d3bca0fd6.jpg",
        "ingredientes": ["Té negro", "Leche", "Azúcar morena", "Perlas de tapioca", "Hielo"],
    },
    {
        "id": 4,
        "nombre": "Coconut Latte",
        "precio": 65,
        "imagen": "https://i.pinimg.com/736x/fd/38/9a/fd389a0dff5462a003b47ed582862605.jpg",
        "ingredientes": ["Espresso", "Leche de coco", "Jarabe de coco", "Hielo"],
    },
    {
        "id": 5,
        "nombre": "Latte Helado",
        "precio": 60,
        "imagen": "img/latte_helado.png",
        "ingredientes": ["Espresso", "Leche", "Hielo"],
    },
    {
        "id": 6,
        "nombre": "Café Americano",
        "precio": 45,
        "imagen": "https://i.pinimg.com/1200x/4e/3d/c8/4e3dc8baad6fcfe6c8e08f8d32a1ae43.jpg",
        "ingredientes": ["Espresso", "Agua caliente"],
    },
    {
        "id": 7,
        "nombre": "Capuchino",
        "precio": 70,
        "imagen": "https://i.pinimg.com/736x/6a/11/c7/6a11c7f8eaa9103a4455410d5494a499.jpg",
        "ingredientes": ["Espresso", "Leche", "Espuma de leche"],
    },
    {
        "id": 8,
        "nombre": "Moka",
        "precio": 80,
        "imagen": "https://i.pinimg.com/736x/49/d1/e3/49d1e39a00e17186e51fc34b1db3edf4.jpg",
        "ingredientes": ["Espresso", "Leche", "Crema batida", "Chocolate"],
    },
]


def buscar_producto(id_producto):
    """Regresa el producto con ese id, o None si no existe."""
    for p in PRODUCTOS:
        if p["id"] == id_producto:
            return p
    return None
