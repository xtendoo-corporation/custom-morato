from odoo import fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    # El core de Odoo 18.0 (nov-2026) pasó price_unit de digits='Product Price' a
    # min_display_digits='Product Price' (sin redondeo). Se restaura el redondeo a la
    # precisión 'Product Price' (2 decimales) al guardar, como antes de actualizar.
    price_unit = fields.Float(digits="Product Price", min_display_digits=None)
