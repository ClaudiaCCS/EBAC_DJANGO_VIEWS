

from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_productos, name='lista_productos'),

    path(
        'agregar/<int:product_id>/',
        views.agregar_carrito,
        name='agregar_carrito'
    ),

    path(
        'carrito/',
        views.ver_carrito,
        name='ver_carrito'
    ),

    path(
        'checkout/',
        views.procesar_pedido,
        name='procesar_pedido'
    ),

    path(
        'confirmacion/',
        views.confirmacion_pedido,
        name='confirmacion_pedido'
    ),
]
