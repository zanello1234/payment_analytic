{
    'name': 'Analytic Payment',
    'version': '17.0.1.0.0',
    'summary': 'Add analytic account to payments and transfer to account move lines',
    'description': """
        This module adds analytic account functionality to payments and receipts.
        When a payment is confirmed, the analytic account is automatically 
        transferred to the corresponding account move lines.
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'category': 'Accounting',
    'depends': ['account', 'analytic'],
    'data': [
        'security/ir.model.access.csv',
        'views/account_payment_views.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
