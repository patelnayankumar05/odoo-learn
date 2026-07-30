from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class ResPartner(models.Model):
    _inherit = 'res.partner'

    about_contact = fields.Html(string='About Person')
    age = fields.Integer(string='Age')

    @api.constrains('age')
    def _check_age(self):
        for partner in self:
            if partner.age and partner.age < 8:
                raise ValidationError(_("You are not eligible"))
