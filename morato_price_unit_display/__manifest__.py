{
    "name": "Morato - Precio unitario redondeado a 2 decimales (como antes de nov-2026)",
    "summary": "Restaura el redondeo de price_unit a la precisión 'Product Price' en pedidos de venta y facturas",
    "description": """
A partir del core de Odoo 18.0 de noviembre de 2026 el campo ``price_unit`` de las líneas de
pedido de venta y de factura pasó de ``digits='Product Price'`` (redondea a 2 decimales al guardar)
a ``min_display_digits='Product Price'`` (guarda el valor completo y la pantalla muestra hasta 6 decimales).

En Morato el precio unitario de los clientes con Recargo de Equivalencia sale de remapear el
IVA incluido (p. ej. 1,00 * 1,114 / 1,10 = 1,0127272727). Antes se guardaba 1,01 y el total de
15 unidades era 15,15; con el core nuevo se guardaba el valor exacto y el total pasaba a 15,19.

Este módulo restaura el comportamiento anterior: ``price_unit`` vuelve a redondearse a la
precisión 'Product Price' al guardar (y a mostrarse con esa precisión), en sale.order.line y
account.move.line. Los pedidos y facturas ya guardados no se modifican.
""",
    "version": "18.0.2.0.0",
    "category": "Sales",
    "author": "Xtendoo",
    "website": "https://www.xtendoo.es",
    "license": "LGPL-3",
    "depends": ["sale", "account"],
    "data": [],
    "installable": True,
    "application": False,
    "auto_install": False,
}
