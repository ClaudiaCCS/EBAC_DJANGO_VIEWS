

from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from ecommerce.models import ProductModel

from decimal import Decimal
from django.db import transaction
from .forms import CheckoutForm
from .models import Order, OrderItem


# Mostrar catálogo de productos
def lista_productos(request):

    productos = ProductModel.objects.all()

    contexto = {
        'productos': productos
    }

    return render(request, 'ventas/ventas.html', contexto)


# Agregar productos al carrito
@require_POST
def agregar_carrito(request, product_id):

    producto = get_object_or_404(ProductModel, id=product_id)

    carrito = request.session.get('carrito', {})

    producto_id = str(producto.id)

    carrito[producto_id] = carrito.get(producto_id, 0) + 1

    request.session['carrito'] = carrito

    return redirect('lista_productos')


# Consultar carrito de compras
def ver_carrito(request):

    carrito = request.session.get('carrito', {})

    productos_ids = carrito.keys()

    productos = ProductModel.objects.filter(id__in=productos_ids)

    elementos_carrito = []
    total = 0

    for producto in productos:

        cantidad = carrito[str(producto.id)]

        subtotal = producto.price * cantidad

        elementos_carrito.append({
            'producto': producto,
            'cantidad': cantidad,
            'subtotal': subtotal
        })

        total += subtotal

    contexto = {
        'elementos_carrito': elementos_carrito,
        'total': total
    }

    return render(request, 'ventas/carrito.html', contexto)



# Mostrar formulario y procesar la compra
def procesar_pedido(request):

    carrito = request.session.get('carrito', {})

    if not carrito:
        return redirect('lista_productos')

    if request.method == 'POST':

        form = CheckoutForm(request.POST)

        if form.is_valid():

            productos = ProductModel.objects.filter(
                id__in=carrito.keys()
            )

            total = Decimal('0.00')
            detalles = []

            for producto in productos:

                cantidad = carrito.get(str(producto.id), 0)

                precio = Decimal(str(producto.price))
                subtotal = precio * cantidad

                total += subtotal

                detalles.append({
                    'producto': producto,
                    'cantidad': cantidad,
                    'precio': precio,
                    'subtotal': subtotal
                })

            if not detalles:
                return redirect('lista_productos')

            # Registrar pedido y detalles en una transacción
            with transaction.atomic():

                pedido = Order.objects.create(
                    customer_name=form.cleaned_data['customer_name'],
                    customer_email=form.cleaned_data['customer_email'],
                    shipping_address=form.cleaned_data['shipping_address'],
                    total=total,
                    status='pendiente'
                )

                for detalle in detalles:

                    OrderItem.objects.create(
                        order=pedido,
                        product=detalle['producto'],
                        product_title=detalle['producto'].title,
                        unit_price=detalle['precio'],
                        quantity=detalle['cantidad'],
                        subtotal=detalle['subtotal']
                    )

            # Guardar referencia del último pedido
            request.session['ultimo_pedido'] = pedido.id

            # Vaciar carrito
            request.session['carrito'] = {}

            return redirect('confirmacion_pedido')

    else:
        form = CheckoutForm()

    return render(
        request,
        'ventas/checkout.html',
        {'form': form}
    )


# Mostrar confirmación de compra
def confirmacion_pedido(request):

    pedido_id = request.session.get('ultimo_pedido')

    if not pedido_id:
        return redirect('lista_productos')

    pedido = get_object_or_404(
        Order,
        id=pedido_id
    )

    contexto = {
        'pedido': pedido,
        'detalles': pedido.items.all()
    }

    return render(
        request,
        'ventas/confirmacion.html',
        contexto
    )


