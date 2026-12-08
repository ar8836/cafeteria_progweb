from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("cafeteria", "0001_initial"),
    ]

    operations = [
        # quitamos las tablas de la primera version
        migrations.DeleteModel(name="ItemPedido"),
        migrations.DeleteModel(name="Pedido"),
        migrations.DeleteModel(name="Reservacion"),
        # y creamos las 4 tablas planas
        migrations.CreateModel(
            name="Cliente",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombres", models.CharField(max_length=100)),
                ("apellidos", models.CharField(max_length=100)),
                ("telefono", models.CharField(max_length=10)),
                ("correo", models.EmailField(max_length=254)),
                ("direccion", models.CharField(blank=True, max_length=200)),
            ],
        ),
        migrations.CreateModel(
            name="Reservacion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre_cliente", models.CharField(max_length=200)),
                ("fecha", models.DateField()),
                ("hora", models.TimeField()),
                ("personas", models.PositiveSmallIntegerField()),
                ("notas", models.TextField(blank=True)),
            ],
        ),
        migrations.CreateModel(
            name="Pago",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("titular", models.CharField(max_length=100)),
                ("numero_tarjeta", models.CharField(max_length=19)),
                ("expiracion", models.CharField(max_length=5)),
                ("monto", models.DecimalField(decimal_places=2, max_digits=8)),
                ("estado", models.CharField(default="Aprobado", max_length=20)),
            ],
        ),
        migrations.CreateModel(
            name="Pedido",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre_cliente", models.CharField(max_length=200)),
                ("detalle", models.TextField()),
                ("direccion_entrega", models.CharField(max_length=200)),
                ("total", models.DecimalField(decimal_places=2, max_digits=8)),
            ],
        ),
    ]
