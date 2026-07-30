from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    about_contact = fields.Html(string='About Contact')
