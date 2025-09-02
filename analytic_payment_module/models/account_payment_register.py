from odoo import models, fields, api


class AccountPaymentRegister(models.TransientModel):
    _inherit = 'account.payment.register'

    analytic_account_id = fields.Many2one(
        'account.analytic.account',
        string='Analytic Account',
        help='Analytic account to be used in the payment journal entries'
    )

    def _create_payment_vals_from_wizard(self, batch_result):
        """Override to include analytic account in payment creation"""
        payment_vals = super()._create_payment_vals_from_wizard(batch_result)
        
        if self.analytic_account_id:
            payment_vals['analytic_account_id'] = self.analytic_account_id.id
            
        return payment_vals

    def _create_payment_vals_from_batch(self, batch_result):
        """Override to include analytic account in batch payment creation"""
        payment_vals = super()._create_payment_vals_from_batch(batch_result)
        
        if self.analytic_account_id:
            payment_vals['analytic_account_id'] = self.analytic_account_id.id
            
        return payment_vals
