{
    'name': 'Anqad Library',
    'version': '1.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/book_views.xml',
        'views/member_views.xml',
        'views/borrow_views.xml',
    ],
    'demo': ['demo/demo.xml'],
    'installable': True,
    'application': True,
}