from odoo import models, fields
from odoo.exceptions import UserError


class InstituteBatch(models.Model):
    _name = 'institute.batch'
    _description = 'Institute Batch'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'start_date desc'

    # --------------------------------------------------
    # BASIC DETAILS
    # --------------------------------------------------

    name = fields.Char(
        string='Batch Name',
        required=True,
        tracking=True
    )

    course_id = fields.Many2one(
        'institute.course',
        string='Course',
        required=True,
        tracking=True
    )

    trainer_id = fields.Many2one(
        'res.users',
        string='Trainer',
        tracking=True
    )

    start_date = fields.Date(
        string='Start Date',
        required=True,
        tracking=True
    )

    end_date = fields.Date(
        string='End Date',
        tracking=True
    )

    # --------------------------------------------------
    # STATUS
    # --------------------------------------------------

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('running', 'Running'),
            ('completed', 'Completed'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        tracking=True
    )

    # --------------------------------------------------
    # RELATIONS
    # --------------------------------------------------

    student_ids = fields.One2many(
        'institute.student',
        'batch_id',
        string='Students'
    )

    # --------------------------------------------------
    # ACTION METHODS
    # --------------------------------------------------

    def action_start_batch(self):
        for record in self:
            if record.state != 'draft':
                raise UserError("Only draft batches can be started.")
            record.state = 'running'

    def action_complete_batch(self):
        for record in self:
            if record.state != 'running':
                raise UserError("Only running batches can be completed.")
            record.state = 'completed'

    def action_cancel_batch(self):
        for record in self:
            record.state = 'cancelled'
