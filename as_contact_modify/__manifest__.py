# -*- coding: utf-8 -*-
{
    'name': 'Contact Modify',
    'version': '19.0.1.0.1',
    'category': 'Contact',
    'summary': 'Contact',
    'description': """Contact""",
    'author': 'Atharva System',
    'support': 'support@atharvasystem.com',
    'website': 'https://www.atharvasystem.com/odoo-development',
    'license': 'OPL-1',
    'depends': ['contacts', 'sale'],
    'data': [
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
    ],
    'images': ['static/description/main.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
