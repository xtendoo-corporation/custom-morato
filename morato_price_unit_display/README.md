# morato_price_unit_display

Muestra el **precio unitario con 2 decimales** en las líneas de pedido de venta y de factura
(lista, formulario y tarjeta móvil) **sin redondear lo guardado**.

Causa: el core de Odoo 18.0 (merge de nov-2026) cambió `price_unit` de `digits='Product Price'` a
`min_display_digits='Product Price'`; los precios que salen de dividir el precio de la caja entre las
unidades (p. ej. 15,19 / 15) ya no se redondean y se ven con hasta 6 decimales.

Opción elegida (A): conservar el valor exacto (los totales no cambian) y solo limitar la visualización.
