from odoo import fields, models


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    # Ver sale_order_line.py: se restaura el redondeo de price_unit a 'Product Price'.
    price_unit = fields.Float(digits="Product Price", min_display_digits=None)
