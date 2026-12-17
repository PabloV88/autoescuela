# -*- coding: utf-8 -*-
{
    'name': "Autoescuela",

    'summary': "Gestion de colecciones de alumnos en una autoescuela",

    'description': """
        Este es un módulo de pruebas que trata acerca de cómo construir un módulo en Odoo 17
    """,

    'author': "Pablo Javier Vives",
    'website': "https://site.educa.madrid.org",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Administracion',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    # indicamos que es un aaplicacion
    'application' : True,
}

