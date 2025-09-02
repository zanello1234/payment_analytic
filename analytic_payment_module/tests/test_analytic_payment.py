from odoo.tests.common import TransactionCase


class TestAnalyticPayment(TransactionCase):

    def setUp(self):
        super().setUp()
        self.env = self.env(context=dict(self.env.context, tracking_disable=True))
        
        # Create test analytic account
        self.analytic_plan = self.env['account.analytic.plan'].create({
            'name': 'Test Plan',
        })
        self.analytic_account = self.env['account.analytic.account'].create({
            'name': 'Test Analytic Account',
            'plan_id': self.analytic_plan.id,
        })
        
        # Create test partner
        self.partner = self.env['res.partner'].create({
            'name': 'Test Partner',
        })
        
        # Get test journal
        self.journal = self.env['account.journal'].search([
            ('type', '=', 'bank')
        ], limit=1)

    def test_payment_with_analytic_account(self):
        """Test that analytic account is transferred to move lines"""
        # Create payment with analytic account
        payment = self.env['account.payment'].create({
            'payment_type': 'outbound',
            'partner_type': 'supplier',
            'partner_id': self.partner.id,
            'amount': 100.0,
            'journal_id': self.journal.id,
            'analytic_account_id': self.analytic_account.id,
        })
        
        # Post the payment
        payment.action_post()
        
        # Check that move lines have analytic distribution
        move_lines = payment.move_id.line_ids.filtered(
            lambda l: l.account_id.account_type == 'liability_payable'
        )
        
        self.assertTrue(move_lines, "Should have payable move lines")
        for line in move_lines:
            self.assertTrue(line.analytic_distribution, "Move line should have analytic distribution")
            self.assertIn(str(self.analytic_account.id), line.analytic_distribution)
            self.assertEqual(
                line.analytic_distribution[str(self.analytic_account.id)], 
                100.0,
                "Analytic distribution should be 100%"
            )
