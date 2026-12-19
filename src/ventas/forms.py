
from django import forms


class CheckoutForm(forms.Form):

    customer_name = forms.CharField(
        label='Nombre completo',
        max_length=150
    )

    customer_email = forms.EmailField(
        label='Correo electrónico'
    )

    shipping_address = forms.CharField(
        label='Dirección de envío',
        widget=forms.Textarea(attrs={
            'rows': 4
        })
    )
