from odoo import models, fields, api


class AccountPayment(models.Model):
    _inherit = 'account.payment'

    analytic_account_id = fields.Many2one(
        'account.analytic.account',
        string='Analytic Account',
        help='Analytic account to be used in the payment journal entries'
    )

    def action_post(self):
        """Override to add analytic distribution after posting"""
        result = super().action_post()
        
        for payment in self:
            if payment.analytic_account_id and payment.move_id:
                # Create analytic distribution
                analytic_distribution = {str(payment.analytic_account_id.id): 100.0}
                
                for line in payment.move_id.line_ids:
                    # Apply to ALL lines (including bank/cash accounts)
                    line.write({'analytic_distribution': analytic_distribution})
        
        return result
