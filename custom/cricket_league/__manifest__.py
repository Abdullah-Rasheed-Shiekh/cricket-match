# -*- coding: utf-8 -*-
{
    'name': "cricket_league",

    'summary': "Cricket League Management System",

    'description': """
Long description of module's purpose
    """,

    'author': "Abdullah Rasheed",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '17.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'data/cricket_match_sequence.xml',
        'views/cricket_team_views.xml',
        'views/cricket_player_views.xml',
        'views/cricket_match_views.xml',
        'views/cricket_performance_views.xml',
        'views/cricket_league_menus.xml',
        'views/res_partner_views.xml',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

