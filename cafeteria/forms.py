import datetime
from django import forms


class ReservacionForm(forms.Form):
    nombres = forms.CharField(max_length=100, label="Nombre(s)")
    apellidos = forms.CharField(max_length=100, label="Apellidos")
    telefono = forms.CharField(max_length=10, label="Teléfono (10 dígitos)")
    correo = forms.EmailField(label="Correo electrónico")
    fecha = forms.DateField(label="Fecha", widget=forms.DateInput(attrs={"type": "date"}))
    hora = forms.TimeField(label="Hora", widget=forms.TimeInput(attrs={"type": "time"}))
    personas = forms.IntegerField(min_value=1, max_value=10, label="Número de personas")
    notas = forms.CharField(required=False, label="Notas adicionales (opcional)",
                                  widget=forms.Textarea(attrs={"rows": 3}))

    def clean_telefono(self):
        tel = self.cleaned_data["telefono"].strip()
        if not (tel.isdigit() and len(tel) == 10):
            raise forms.ValidationError("El teléfono debe tener exactamente 10 números.")
        return tel

    def clean_fecha(self):
        fecha = self.cleaned_data["fecha"]
        if fecha < datetime.date.today():
            raise forms.ValidationError("La fecha no puede ser anterior a hoy.")
        return fecha

    def clean_hora(self):
        hora = self.cleaned_data["hora"]
        # la cafeteria abre de 8:00 a 21:00
        if hora < datetime.time(8, 0) or hora > datetime.time(21, 0):
            raise forms.ValidationError("Nuestro horario es de 8:00 a 21:00.")
        return hora


class PagoForm(forms.Form):
    nombres = forms.CharField(max_length=100, label="Nombre(s)")
    apellidos = forms.CharField(max_length=100, label="Apellidos")
    telefono = forms.CharField(max_length=10, label="Teléfono (10 dígitos)")
    correo = forms.EmailField(label="Correo electrónico")
    direccion = forms.CharField(max_length=200, label="Dirección de entrega")
    titular = forms.CharField(max_length=100, label="Nombre del titular de la tarjeta")
    tarjeta = forms.CharField(label="Número de tarjeta (16 dígitos)")
    vencimiento = forms.CharField(label="Vencimiento (MM/AA)", max_length=5)
    cvv = forms.CharField(label="CVV (3 dígitos)", max_length=3)

    def clean_telefono(self):
        tel = self.cleaned_data["telefono"].strip()
        if not (tel.isdigit() and len(tel) == 10):
            raise forms.ValidationError("El teléfono debe tener exactamente 10 números.")
        return tel

    def clean_tarjeta(self):
        # quitamos espacios por si el usuario los escribe
        num = self.cleaned_data["tarjeta"].replace(" ", "")
        if not (num.isdigit() and len(num) == 16):
            raise forms.ValidationError("La tarjeta debe tener 16 dígitos.")
        return num

    def clean_vencimiento(self):
        venc = self.cleaned_data["vencimiento"].strip()
        partes = venc.split("/")
        if len(partes) != 2 or not (partes[0].isdigit() and partes[1].isdigit()):
            raise forms.ValidationError("Usa el formato MM/AA, por ejemplo 08/28.")
        mes = int(partes[0])
        anio = 2000 + int(partes[1])
        if mes < 1 or mes > 12:
            raise forms.ValidationError("El mes debe estar entre 01 y 12.")
        hoy = datetime.date.today()
        if anio < hoy.year or (anio == hoy.year and mes < hoy.month):
            raise forms.ValidationError("La tarjeta está vencida.")
        return venc

    def clean_cvv(self):
        cvv = self.cleaned_data["cvv"].strip()
        if not (cvv.isdigit() and len(cvv) == 3):
            raise forms.ValidationError("El CVV debe tener 3 dígitos.")
        return cvv
