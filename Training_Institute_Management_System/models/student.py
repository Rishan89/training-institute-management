from datetime import date
from odoo import models, fields
from odoo.exceptions import UserError


class InstituteStudent(models.Model):
    _name = 'institute.student'
    _description = 'Institute Student'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Student Name',
        required=True,
        tracking=True
    )

    email = fields.Char(string='Email Address')
    phone = fields.Char(string='Contact Number')

    course_id = fields.Many2one(
        'institute.course',
        string='Course',
        required=True,
        tracking=True
    )

    batch_id = fields.Many2one(
        'institute.batch',
        string='Batch',
        required=True,
        tracking=True
    )

    admission_date = fields.Date(
        string='Admission Date',
        default=fields.Date.context_today
    )

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('active', 'Active'),
            ('completed', 'Completed'),
            ('dropped', 'Dropped'),
        ],
        string='Status',
        default='draft',
        tracking=True
    )
    
    student_ref = fields.Char(
        string='Student ID',
        readonly=True,
        copy=False
    )

    def action_confirm_admission(self):
        for record in self:
            if record.state != 'draft':
                raise UserError("Only students in Draft state can be activated.")
            record.state = 'active'

    def action_mark_completed(self):
        for record in self:
            if record.state != 'active':
                raise UserError("Only active students can be marked as completed.")
            record.state = 'completed'

    def action_mark_dropped(self):
        for record in self:
            record.state = 'dropped'

    def action_print_certificate(self):
        
        if self.state != 'completed':
            raise UserError("Certificate can only be generated for completed students.")
        else:
            return self.env.ref(
            'Training_Institute_Management_System.action_student_certificate_report'
        ).report_action(self)
    
    def action_confirm_admission(self):
        for record in self:
            if record.state != 'draft':
                raise UserError("Only students in Draft state can be activated....................")
        
        # Call sequence only if it hasn't been generated yet
        if not record.student_ref:
            record.student_ref = self.env['ir.sequence'].next_by_code('student.sequence')
            
        record.state = 'active'