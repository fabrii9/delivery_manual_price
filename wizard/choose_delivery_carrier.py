# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models


class ChooseDeliveryCarrier(models.TransientModel):
    _inherit = 'choose.delivery.carrier'

    # Sobreescribir display_price para quitar readonly y permitir edición manual
    display_price = fields.Float(string='Cost', readonly=False)

    @api.onchange('display_price')
    def _onchange_display_price_manual(self):
        """Sincroniza delivery_price cuando el usuario edita el precio manualmente."""
        self.delivery_price = self.display_price
