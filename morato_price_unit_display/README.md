# morato_price_unit_display (v2: redondeo de price_unit)

Restaura el **redondeo de `price_unit` a 'Product Price' (2 decimales)** al guardar, en líneas de
pedido de venta y de factura, como antes de la actualización del core de nov-2026.

Causa: el core de Odoo 18.0 cambió `price_unit` de `digits='Product Price'` a
`min_display_digits='Product Price'`. En Morato los clientes con Recargo de Equivalencia tienen un
precio con IVA incluido remapeado (1,00 -> 1,0127272727); antes se guardaba 1,01 (15 uds = 15,15) y
con el core nuevo se guardaba exacto (15 uds = 15,19).

Los pedidos/facturas ya guardados con más decimales no se modifican.
(La versión 1 del módulo solo ajustaba la visualización; el nombre se mantiene para no desinstalar.)
