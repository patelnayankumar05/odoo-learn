from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    about_contact = fields.Html(string='About Contact', related='partner_id.about_contact', readonly=True)
