# -*- coding: utf-8 -*-
{
    'name': "Motsoft Disable Global Create",

    'summary': "Deshabilita de manera global el Crear/Crear y Editar para los campos many2one/many2many.",

    'description': """
Este módulo deshabilita globalmente las opciones:
    - "Create..." 
    - "Create and Edit..."
    En todos los campos Many2one y Many2many del sistema.    
    """,

    'author': "Motsoft",
    'website': "",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Customizations',
    'version': '17.0.0.1',

    # any module necessary for this one to work correctly
    'depends': [
        'base'
    ],

    "assets": {
        "web.assets_backend": [
            "motsoft_disable_global_create/static/src/js/disable_create.js",
        ],
    },
}
