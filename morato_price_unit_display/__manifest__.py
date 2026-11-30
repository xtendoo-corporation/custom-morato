{
    "name": "Morato - Precio unitario con 2 decimales en pantalla",
    "summary": "Muestra el precio unitario con 2 decimales en pedidos y facturas sin redondear el valor guardado",
    "description": """
A partir del core de Odoo 18.0 de noviembre de 2026 el campo ``price_unit`` de las líneas de
pedido de venta y de factura pasó de ``digits='Product Price'`` (redondea a 2 decimales al guardar)
a ``min_display_digits='Product Price'`` (guarda el valor completo y la pantalla muestra todos los
decimales que tenga, hasta 6).

En Morato el precio unitario sale del precio de la caja entre las unidades (p. ej. 15,19 / 15 =
1,0127272727), así que ahora se veían precios como 1,012727.

Este módulo NO cambia lo que se guarda (los totales siguen siendo exactos): solo fuerza a 2 decimales
la visualización del precio unitario en las vistas de líneas (lista, formulario y tarjeta móvil)
de pedidos de venta y facturas.
""",
    "version": "18.0.1.0.0",
    "category": "Sales",
    "author": "Xtendoo",
    "website": "https://www.xtendoo.es",
    "license": "LGPL-3",
    "depends": ["sale", "account"],
    "data": [
        "views/sale_order_views.xml",
        "views/account_move_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
