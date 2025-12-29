from odoo import models, fields, api
from odoo.exceptions import UserError

class InstituteFee(models.Model):
    _name = 'institute.fee'
    _description = 'Student Fee'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='Fee Reference',
        default='New',
        copy=False,
        readonly=True,
    )
    
  

    student_id = fields.Many2one(
        'institute.student',
        string='Student',
        required=True,
        tracking=True
    )

    course_id = fields.Many2one(
        related='student_id.course_id',
        string='Course',
        store=True,
        readonly=True
    )

    batch_id = fields.Many2one(
        related='student_id.batch_id',
        string='Batch',
        store=True,
        readonly=True
    )

    total_fee = fields.Monetary(
        string='Total Fee',
        compute='_compute_total_fee',
        store=True,
        readonly=False, # Allows you to give a manual discount if needed
        tracking=True
    )

    paid_amount = fields.Monetary(
        string='Paid Amount',
        tracking=True
    )

    due_amount = fields.Monetary(
        string='Due Amount',
        compute='_compute_due_amount',
        store=True
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id.id
    )

    payment_date = fields.Date(
        string='Last Payment Date'
    )

   


    state = fields.Selection([
        ('draft', 'Draft'),
        ('partial', 'Partially Paid'),
        ('paid', 'Paid')
    ], default='draft', tracking=True)

    # -----------------------------
    # COMPUTE METHODS
    # -----------------------------

    @api.depends('total_fee', 'paid_amount')
    def _compute_due_amount(self):
        for rec in self:
            rec.due_amount = rec.total_fee - rec.paid_amount
            

    # -----------------------------
    # ORM OVERRIDES
    # -----------------------------

    @api.model
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'fee.receipt.sequence'
                ) or 'New'
        return super().create(vals_list)

    @api.depends('student_id')
    def _compute_total_fee(self):
        for rec in self:
            if rec.student_id and rec.student_id.course_id:
                # This sets the fee once when student is selected
                rec.total_fee = rec.student_id.course_id.fee_amount
            else:
                rec.total_fee = 0.0
    


    # -----------------------------
    # ACTIONS
    # -----------------------------

    def action_register_payment(self):
        for rec in self:
            if rec.paid_amount >= rec.total_fee:
                rec.state = 'paid'
            elif rec.paid_amount > 0:
                rec.state = 'partial'
            else:
                rec.state = 'draft'
