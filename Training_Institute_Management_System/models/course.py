from odoo import models, fields
from odoo.exceptions import UserError


class InstituteCourse(models.Model):
    _name = 'institute.course'
    _description = 'Institute Course'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    # --------------------------------------------------
    # BASIC DETAILS
    # --------------------------------------------------

    name = fields.Char(
        string='Course Name',
        required=True,
        tracking=True
    )

    code = fields.Char(
        string='Course Code',
        required=True,
        copy=False
    )

    duration = fields.Char(
        string='Duration',
        help='Example: 3 Months, 6 Weeks',
        tracking=True
    )

    fee_amount = fields.Float(
        string='Course Fee',
        tracking=True
    )

    description = fields.Text(string='Description')

    # --------------------------------------------------
    # STATUS
    # --------------------------------------------------

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('active', 'Active'),
            ('inactive', 'Inactive')
        ],
        string='Status',
        default='draft',
        tracking=True
    )

    # --------------------------------------------------
    # RELATIONS
    # --------------------------------------------------

    batch_ids = fields.One2many(
        'institute.batch',
        'course_id',
        string='Batches'
    )

    student_ids = fields.One2many(
        'institute.student',
        'course_id',
        string='Students'
    )



    def action_activate_course(self):
        for record in self:
            if record.state != 'draft':
                raise UserError("Only draft courses can be activated.")
            record.state = 'active'

    def action_deactivate_course(self):
        for record in self:
            record.state = 'inactive'
