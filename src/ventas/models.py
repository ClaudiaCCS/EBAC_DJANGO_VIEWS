
from django.db import models
from ecommerce.models import ProductModel


class Order(models.Model):

    customer_name = models.CharField(max_length=150)
    customer_email = models.EmailField()
    shipping_address = models.TextField()

    total = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('procesado', 'Procesado'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pendiente'
    )

    def __str__(self):
        return f"Pedido #{self.id} - {self.customer_name}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        related_name='items',
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        ProductModel,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    product_title = models.CharField(max_length=200)

    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    quantity = models.PositiveIntegerField(default=1)

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.product_title} - {self.quantity}"
