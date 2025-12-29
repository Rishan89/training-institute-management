# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class InstituteAttendance(models.Model):
    _name = 'institute.attendance'
    _description = 'Student Attendance'
    _order = 'date desc'

    
    

    date = fields.Date(
        string='Attendance Date',
        required=True,
        default=fields.Date.context_today
    )

    batch_id = fields.Many2one(
        'institute.batch',
        string='Batch',
        required=True
    )

    course_id = fields.Many2one(
        related='batch_id.course_id',
        string='Course',
        store=True,
        readonly=True
    )

    trainer_id = fields.Many2one(
        'res.users',
        string='Trainer',
        related='batch_id.trainer_id',
        store=True,
        readonly=True
    )

    line_ids = fields.One2many(
        'institute.attendance.line',
        'attendance_id',
        string='Attendance Lines'
    )

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed')
        ],
        default='draft',
        tracking=True
    )

    
    def action_confirm(self):
        if not self.line_ids:
            raise ValidationError("Please mark attendance before confirming.")
        self.state = 'confirmed'


class InstituteAttendanceLine(models.Model):
    _name = 'institute.attendance.line'
    _description = 'Attendance Line'

    attendance_id = fields.Many2one(
        'institute.attendance',
        required=True,
        ondelete='cascade'
    )

    student_id = fields.Many2one(
        'institute.student',
        string='Student',
        required=True,
        domain="[('batch_id', '=', parent.batch_id)]"
    )

    status = fields.Selection(
        [
            ('present', 'Present'),
            ('absent', 'Absent')
        ],
        string='Status',
        default='present',
        required=True
    )
